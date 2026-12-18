# /// script
# requires-python = ">=3.11"
# dependencies = ["pytest>=8.0", "pyyaml>=6.0.2,<7"]
# ///
"""Tests for research_record.py.

Run: uv run --with pytest --with pyyaml pytest tests/product-design/bmad-agent-ux-researcher/test_research_record.py
"""

import importlib.util
import json
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[3] / "skills/product-design/bmad-agent-ux-researcher/scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


record = load("research_record")


def run(module, capsys, *argv):
    assert module.main(list(argv)) == 0
    return json.loads(capsys.readouterr().out)


def item(folder, name, **fields):
    lines = "\n".join(f"{k}: {v}" for k, v in fields.items())
    (folder / name).write_text(f"---\n{lines}\n---\n\n## Claim\n")


def test_record_scan(tmp_path, capsys):
    k = tmp_path / "knowledge"
    k.mkdir()
    base = dict(title="t", domain="billing", origin="field", studies=1)
    item(k, "K-1-a.md", id="K-1", confidence="medium", status="validated", last_confirmed="2025-01-10", **base)
    item(k, "K-2-b.md", id="K-2", confidence="low", status="draft", last_confirmed="2026-11-01", **base)
    item(k, "K-4-c.md", id="K-4", confidence="high", status="validated", last_confirmed="2026-10-01", **(base | {"origin": "secondary"}))
    out = run(record, capsys, "scan", "--record", str(tmp_path), "--today", "2026-12-18")
    assert out["next_id"] == "K-5"
    assert out["drafts"] == ["K-2"]
    assert out["stale"] == ["K-1"]
    assert any("ceiling" in p["problem"] for p in out["problems"])


def test_record_missing_folder(tmp_path, capsys):
    assert record.main(["scan", "--record", str(tmp_path / "nope")]) == 1
