import yaml
from src.indexical_bridge.preflight import preflight_check

def test_preflight_pass():
    data = yaml.safe_load(open("examples/mwe_meeting.yaml","r",encoding="utf-8"))
    report = data["document"]["content"]
    CL = data["context_ledger"]
    res = preflight_check(report, CL, verbose=False)
    assert res["status"] == "PASS"
