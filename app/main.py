from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from pathlib import Path
import subprocess, tempfile, shutil, json

app = FastAPI(title="Autonomous Code Reviewer", version="1.0.0")

class RepoIn(BaseModel):
    path: str

def run_cmd(cmd, cwd=None):
    p = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
    return {"code": p.returncode, "out": p.stdout, "err": p.stderr}

def analyze(path: Path):
    res = {}
    res["ruff"] = run_cmd("ruff check .", cwd=path)
    res["bandit"] = run_cmd("bandit -r .", cwd=path)
    res["black_check"] = run_cmd("black --check .", cwd=path)
    # naive suggestions
    suggestions = []
    if "F401" in (res["ruff"]["out"] + res["ruff"]["err"]):
        suggestions.append("Remove unused imports (ruff F401).")
    if "B101" in res["bandit"]["out"]:
        suggestions.append("Bandit found assert usage in production code (B101).")
    res["suggestions"] = suggestions
    return res

@app.post("/review")
def review(inp: RepoIn):
    p = Path(inp.path).resolve()
    if not p.exists():
        return {"error": "path not found"}
    return analyze(p)
