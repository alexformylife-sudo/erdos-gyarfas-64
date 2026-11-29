w["l42_candidate"]["do_not_encode"] = (ws / "brain_io/_t061_encode.txt").read_text()
assert "Theorem 2.3" in w["l42_candidate"]["do_not_encode"]
assert "T-060 Choice (b)" in w["l42_candidate"]["do_not_encode"]

prev = json.loads((ws / "inbox/REFEREE_T-059.json").read_text())
assert prev["standing"]
assert prev["user_authorization"]
ol59 = prev["payload"]["orch_local_not_opus"]

