import argparse, json
from pathlib import Path
from app.main import analyze

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--path", required=True)
    args = ap.parse_args()
    p = Path(args.path).resolve()
    out = analyze(p)
    print(json.dumps(out, indent=2))
