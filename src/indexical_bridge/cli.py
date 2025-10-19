from __future__ import annotations
import argparse, json, sys, yaml
from .binding import bind_deixis
from .commutator import compute_chi, preflight_check

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="YAML file with document and context_ledger")
    ap.add_argument("--ops", default="B,E", help="Pipeline, e.g., B,E or E,B")
    ap.add_argument("--preflight", default="strict", choices=["off","warn","strict"])
    args = ap.parse_args()

    data = yaml.safe_load(open(args.input, "r", encoding="utf-8"))
    report = data.get("document", {}).get("content", "")
    CL = data.get("context_ledger", {})

    pf = preflight_check(report, CL, verbose=True)
    if args.preflight == "strict" and pf.get("status") != "PASS":
        print(json.dumps(pf, ensure_ascii=False, indent=2))
        sys.exit(2)

    def E_func(text: str):
        # trivial extract: return same text for demo
        return text

    if args.ops.replace(" ", "") == "B,E":
        res = compute_chi(report, CL, E_func, bind_deixis, n_bootstrap=100, random_seed=42)
    elif args.ops.replace(" ", "") == "E,B":
        # compute the same χ but the function internally executes both routes
        res = compute_chi(report, CL, E_func, bind_deixis, n_bootstrap=100, random_seed=42)
    else:
        res = {"error": "Unsupported ops"}

    print(json.dumps(res, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
