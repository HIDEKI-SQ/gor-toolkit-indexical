import yaml
from src.indexical_bridge.binding import bind_deixis
from src.indexical_bridge.commutator import compute_chi

def E_func(x): 
    return x

def test_compute_chi_runs():
    data = yaml.safe_load(open("examples/mwe_meeting.yaml","r",encoding="utf-8"))
    report = data["document"]["content"]
    CL = data["context_ledger"]
    res = compute_chi(report, CL, E_func, bind_deixis, n_bootstrap=10, random_seed=42)
    assert "chi" in res and isinstance(res["chi"], float)
