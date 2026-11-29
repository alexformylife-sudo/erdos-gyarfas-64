#!/usr/bin/env python3
"""
/workspace/erdos64_workspace/tools/call_external_brain.py
共享 $100 外部强推理 API 外脑统一调用器（v3：锁定绝对路径 + 安全加载 .env.secret + 自动记账 + SSE 流式读取以避开 120s 代理超时 + 失败调用入账）
"""

import argparse
import json
import os
import sys
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone

WORKSPACE = os.environ.get("EG_WORKSPACE", "/workspace/erdos64_workspace")
ENV_SECRET_PATH = os.path.join(WORKSPACE, ".env.secret")
LEDGER_PATH = os.path.join(WORKSPACE, "api_cost_ledger.jsonl")


def load_env_secret(path: str) -> None:
    """安全加载 KEY=VALUE 配置到当前进程环境变量，仅填充未设置项，严禁打印内容。"""
    if not os.path.exists(path):
        return
    with open(path, "r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            if line.startswith("export "):
                line = line[len("export "):].strip()
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            if k and k not in os.environ:
                os.environ[k] = v


def get_cumulative_spend() -> float:
    if not os.path.exists(LEDGER_PATH):
        return 0.0
    total = 0.0
    with open(LEDGER_PATH, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
                total += float(rec.get("estimated_usd", 0.0))
            except Exception:
                continue
    return total


def append_ledger(record: dict) -> None:
    os.makedirs(os.path.dirname(LEDGER_PATH), exist_ok=True)
    with open(LEDGER_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def _safe_err_body(raw: str, limit: int = 500) -> str:
    """Truncate an error body and never echo credential-like substrings."""
    text = (raw or "").replace("\r", " ")
    lowered = text.lower()
    for marker in ("authorization:", "bearer ", "api_key", "api-key", "ext_api_key"):
        if marker in lowered:
            return "[redacted error body]"
    return text[:limit]


def parse_sse_chat(resp) -> tuple:
    """Parse an OpenAI-compatible SSE stream. Returns (content, usage_dict)."""
    content_parts = []
    usage = {}
    for raw in resp:
        line = raw.decode("utf-8", errors="replace").strip()
        if not line:
            continue
        if not line.startswith("data:"):
            continue
        data = line[5:].strip()
        if data == "[DONE]":
            break
        try:
            obj = json.loads(data)
        except json.JSONDecodeError:
            continue
        if obj.get("usage"):
            usage = obj["usage"]
        for ch in obj.get("choices") or []:
            delta = ch.get("delta") or {}
            piece = delta.get("content")
            if piece:
                content_parts.append(piece)
            msg = ch.get("message") or {}
            piece2 = msg.get("content")
            if piece2:
                content_parts.append(piece2)
    return "".join(content_parts), usage


def main():
    load_env_secret(ENV_SECRET_PATH)

    soft_cap = float(os.environ.get("EXT_API_SOFT_CAP_USD", "95.0"))
    hard_cap = float(os.environ.get("EXT_API_HARD_CAP_USD", "99.5"))

    parser = argparse.ArgumentParser(description="Call shared $100 External Reasoning Brain")
    parser.add_argument("--caller", required=True, choices=["ORCH", "SCOUT", "THEORIST", "EXPERIMENTER", "VERIFIER", "REFEREE"])
    parser.add_argument("--task-id", required=True)
    parser.add_argument("--round", type=int, required=True)
    parser.add_argument("--system-file", required=True)
    parser.add_argument("--prompt-file", required=True)
    parser.add_argument("--output-file", required=True)
    parser.add_argument("--model", default=None)
    parser.add_argument("--reasoning-effort", default="high", choices=["low", "medium", "high", "none"])
    parser.add_argument("--max-tokens", type=int, default=16000)
    parser.add_argument("--emergency", action="store_true", help="仅限 P0 反例验真或 Phase 4 收尾动用最后 $5 应急池")
    parser.add_argument("--no-stream", action="store_true", help="禁用 SSE 流式读取（默认开启流式，以避免 Cloudflare 120s 代理读超时）")
    args = parser.parse_args()

    api_key = os.environ.get("EXT_API_KEY", "").strip()
    base_url = os.environ.get("EXT_API_BASE_URL", "").strip()
    if not api_key or not base_url:
        print("ERROR: 缺少 EXT_API_KEY 或 EXT_API_BASE_URL（请先配置 /workspace/erdos64_workspace/.env.secret）", file=sys.stderr)
        sys.exit(2)

    spent = get_cumulative_spend()
    cap = hard_cap if args.emergency else soft_cap
    if spent >= cap:
        print(json.dumps({
            "status": "BUDGET_BLOCKED",
            "cumulative_usd": round(spent, 4),
            "active_cap_usd": cap,
            "message": "已达外脑预算上限；若为 P0 反例或 Phase 4 收尾请加 --emergency，否则降级由 Grok Bot 本地完成。"
        }, ensure_ascii=False))
        sys.exit(3)

    default_model = os.environ.get("EXT_API_AUDIT_MODEL") if args.caller in ("VERIFIER", "REFEREE") else os.environ.get("EXT_API_MODEL")
    model = args.model or default_model or os.environ.get("EXT_API_MODEL", "o3")

    with open(args.system_file, "r", encoding="utf-8") as f:
        sys_prompt = f.read()
    with open(args.prompt_file, "r", encoding="utf-8") as f:
        user_prompt = f.read()

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": sys_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "max_completion_tokens": args.max_tokens
    }
    if args.reasoning_effort and args.reasoning_effort != "none":
        payload["reasoning_effort"] = args.reasoning_effort

    use_stream = not args.no_stream
    if use_stream:
        payload["stream"] = True
        payload["stream_options"] = {"include_usage": True}

    headers = {
        "Content-Type": "application/json",
        "Accept": "text/event-stream" if use_stream else "application/json",
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "Authorization": f"Bearer {api_key}"
    }

    def _fail(status_name: str, exit_code: int, http_code=None, err_detail: str = "", elapsed=None) -> None:
        rec = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "round": args.round,
            "caller": args.caller,
            "task_id": args.task_id,
            "model": model,
            "reasoning_effort": args.reasoning_effort,
            "status": status_name,
            "http_code": http_code,
            "error_detail": _safe_err_body(err_detail),
            "stream": use_stream,
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "estimated_usd": 0.0,
            "cumulative_usd": round(spent, 4),
            "wall_time_sec": elapsed,
            "output_file": args.output_file,
            "origin_billing_unknown": True,
            "note": "Failed call recorded at $0; origin-side billing if any is unknown."
        }
        append_ledger(rec)
        if http_code is not None:
            print(f"HTTP_ERROR {http_code}: {_safe_err_body(err_detail)}", file=sys.stderr)
        else:
            print(f"REQUEST_ERROR: {err_detail}", file=sys.stderr)
        sys.exit(exit_code)

    req = urllib.request.Request(
        base_url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST"
    )

    t0 = time.time()
    raw = None
    content = ""
    usage = {}
    try:
        with urllib.request.urlopen(req, timeout=600) as resp:
            ctype = (resp.headers.get("Content-Type") or "").lower()
            if use_stream and ("event-stream" in ctype or "text/plain" in ctype or ctype == ""):
                content, usage = parse_sse_chat(resp)
                if not content and not usage:
                    # Some gateways ignore stream=true and return a single JSON body.
                    leftover = resp.read()
                    if leftover:
                        raw = json.loads(leftover.decode("utf-8"))
            else:
                raw = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        elapsed = round(time.time() - t0, 2)
        _fail("HTTP_ERROR", 4, http_code=e.code, err_detail=err_body, elapsed=elapsed)
    except Exception as e:
        elapsed = round(time.time() - t0, 2)
        _fail("REQUEST_ERROR", 5, err_detail=f"{type(e).__name__}: {e}", elapsed=elapsed)

    elapsed = round(time.time() - t0, 2)
    if raw is not None:
        try:
            content = raw["choices"][0]["message"]["content"]
            usage = raw.get("usage", {}) or usage
        except Exception as e:
            _fail("BAD_RESPONSE", 6, err_detail=f"{type(e).__name__}: {e}", elapsed=elapsed)
    if not content:
        _fail("EMPTY_CONTENT", 6, err_detail="stream or body contained no assistant content", elapsed=elapsed)

    tok_in = int(usage.get("prompt_tokens", 0) or 0)
    tok_out = int(usage.get("completion_tokens", 0) or 0)

    price_in = float(os.environ.get("EXT_API_PRICE_IN_1M", "10.0"))
    price_out = float(os.environ.get("EXT_API_PRICE_OUT_1M", "40.0"))
    est_usd = (tok_in / 1_000_000.0) * price_in + (tok_out / 1_000_000.0) * price_out
    new_total = spent + est_usd

    out_dir = os.path.dirname(args.output_file)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(args.output_file, "w", encoding="utf-8") as f:
        f.write(content)

    record = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "round": args.round,
        "caller": args.caller,
        "task_id": args.task_id,
        "model": model,
        "reasoning_effort": args.reasoning_effort,
        "prompt_tokens": tok_in,
        "completion_tokens": tok_out,
        "estimated_usd": round(est_usd, 5),
        "cumulative_usd": round(new_total, 4),
        "wall_time_sec": elapsed,
        "output_file": args.output_file
    }
    append_ledger(record)
    print(json.dumps({"status": "OK", **record}, ensure_ascii=False))


if __name__ == "__main__":
    main()
