#!/usr/bin/env python3
"""Build the PDF twice in isolated processes and prove byte reproducibility."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from importlib.metadata import version
import platform
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parents[1]
PROD = ROOT / "content/livres/piling-asidi-fa/production"
QA = PROD / "qa"
REPORT = QA / "pdf-reproducibility.json"
PDF = PROD / "piling-asidi-fa.pdf"
COMPARED = {
    "pdf": PDF,
    "pdf_build": QA / "pdf-build.json",
    "pdf_layout_blocks": QA / "pdf-layout-blocks.json",
    "pdf_layout_lines": QA / "pdf-layout-lines.json",
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pipeline_tree_sha256() -> str:
    rows = []
    for path in sorted(SCRIPT_DIR.iterdir()):
        if path.is_file() and path.suffix in {".py", ".cjs", ".txt"}:
            rows.append(f"{path.name}\0{digest(path)}\n")
    return hashlib.sha256("".join(rows).encode("utf-8")).hexdigest()


def build_environment() -> dict:
    packages = {}
    for line in (SCRIPT_DIR / "requirements.txt").read_text(encoding="utf-8").splitlines():
        name, expected = line.split("==", 1)
        installed = version(name)
        assert installed == expected, f"{name} {installed} != pinned {expected}"
        packages[name] = installed
    return {"python": platform.python_version(), "packages": packages}


def run_build(cwd: Path, env_changes: dict[str, str]) -> None:
    env = os.environ.copy()
    env.pop("SOURCE_DATE_EPOCH", None)
    env.update(env_changes)
    subprocess.run(
        [sys.executable, str(SCRIPT_DIR / "build_pdf.py"), "--passes", "3"],
        cwd=cwd, env=env, check=True, capture_output=True, text=True,
    )


def build_report() -> dict:
    variants = [
        {"id": "A", "cwd": "repository_root", "PYTHONHASHSEED": "11", "TZ": "UTC",
         "SOURCE_DATE_EPOCH": "pipeline default (1797076800)"},
        {"id": "B", "cwd": "fresh_temporary_directory", "PYTHONHASHSEED": "987654",
         "TZ": "Pacific/Honolulu", "SOURCE_DATE_EPOCH": "1797076800"},
    ]
    with tempfile.TemporaryDirectory(prefix="piling-repro-") as temp:
        temp_path = Path(temp)
        first = temp_path / "first"
        second_cwd = temp_path / "second-cwd"
        first.mkdir()
        second_cwd.mkdir()
        run_build(ROOT, {"PYTHONDONTWRITEBYTECODE": "1", "PYTHONHASHSEED": "11", "TZ": "UTC"})
        for name, path in COMPARED.items():
            shutil.copyfile(path, first / name)
        run_build(second_cwd, {
            "PYTHONDONTWRITEBYTECODE": "1", "PYTHONHASHSEED": "987654",
            "TZ": "Pacific/Honolulu", "SOURCE_DATE_EPOCH": "1797076800",
        })
        comparisons = {name: path.read_bytes() == (first / name).read_bytes()
                       for name, path in COMPARED.items()}
    assert all(comparisons.values()), f"Non-deterministic outputs: {comparisons}"
    return {
        "schema_version": 1,
        "status": "pass",
        "created_utc": "2026-12-12",
        "passes_per_build": 3,
        "independent_builds": variants,
        "byte_identical": comparisons,
        "pdf_sha256": digest(PDF),
        "pdf_bytes": PDF.stat().st_size,
        "compared_sha256": {name: digest(path) for name, path in COMPARED.items()},
        "pipeline_tree_sha256": pipeline_tree_sha256(),
        "environment": build_environment(),
    }


def check_report() -> None:
    report = json.loads(REPORT.read_text(encoding="utf-8"))
    assert report["status"] == "pass" and all(report["byte_identical"].values())
    assert report["pdf_sha256"] == digest(PDF)
    assert report["pdf_bytes"] == PDF.stat().st_size
    assert report["compared_sha256"] == {name: digest(path) for name, path in COMPARED.items()}
    assert report["pipeline_tree_sha256"] == pipeline_tree_sha256(), (
        "PDF reproducibility evidence predates a pipeline change"
    )
    assert report["environment"] == build_environment(), "Reproducibility environment changed"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Check evidence against current outputs and pipeline")
    args = parser.parse_args()
    if args.check:
        check_report()
        print(f"PASS: reproducibility evidence current for {digest(PDF)}")
        return
    report = build_report()
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    check_report()
    print(json.dumps({"status": report["status"], "pdf_sha256": report["pdf_sha256"],
                      "byte_identical": report["byte_identical"]}, indent=2))


if __name__ == "__main__":
    main()
