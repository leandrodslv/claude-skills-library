# /// script
# requires-python = ">=3.11"
# dependencies = ["pytest>=8.0"]
# ///
"""Tests for research_metrics.py.

Run: uv run --with pytest pytest tests/product-design/bmad-agent-ux-researcher/test_research_metrics.py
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


metrics = load("research_metrics")


def run(module, capsys, *argv):
    assert module.main(list(argv)) == 0
    return json.loads(capsys.readouterr().out)


def test_sus_scores(capsys):
    out = run(metrics, capsys, "sus", "--responses", "5,1,5,1,5,1,5,1,5,1", "--responses", "4,2,4,2,4,2,4,2,4,2", "--responses", "3,3,3,3,3,3,3,3,3,3")
    assert out["scores"] == [100.0, 75.0, 50.0]
    assert out["median"] == 75.0 and out["n"] == 3


def test_sus_rejects_bad_answers(capsys):
    assert metrics.main(["sus", "--responses", "6,1,5,1,5,1,5,1,5,1"]) == 1
    assert capsys.readouterr().err.startswith("error: ")


def test_success_small_sample_has_no_percentage(capsys):
    out = run(metrics, capsys, "success", "--successes", "3", "--n", "5", "--assisted", "1")
    assert out["label"] == "3 of 5" and out["percent"] is None and out["ci95"] is None


def test_success_adjusted_wald(capsys):
    out = run(metrics, capsys, "success", "--successes", "8", "--n", "10")
    assert out["percent"] == 80.0
    low, high = out["ci95"]
    assert 47 < low < 50 and 94 < high < 97


def test_times_median(capsys):
    out = run(metrics, capsys, "times", "--seconds", "60", "90", "300")
    assert out["median"] == 90 and out["n"] == 3


def test_severity_matrix(capsys):
    assert run(metrics, capsys, "severity", "--impact", "blocks", "--frequency", "half")["severity"] == 4
    assert run(metrics, capsys, "severity", "--impact", "slows", "--frequency", "one", "--critical-task")["severity"] == 3
    assert run(metrics, capsys, "severity", "--impact", "minor", "--frequency", "some")["severity"] == 1


def test_ab_significant(capsys):
    out = run(metrics, capsys, "ab", "--control-n", "1000", "--control-conversions", "100", "--variant-n", "1000", "--variant-conversions", "140")
    assert out["difference"] == 4.0 and out["significant"] is True and out["p_value"] < 0.01


def test_cardsort_pairs(tmp_path, capsys):
    f = tmp_path / "sort.csv"
    f.write_text("participant,card,group\np1,A,x\np1,B,x\np1,C,y\np2,A,x\np2,B,y\np2,C,y\n")
    out = run(metrics, capsys, "cardsort", "--csv", str(f))
    pairs = {(p["a"], p["b"]): p for p in out["pairs"]}
    assert pairs[("A", "B")]["together"] == 1 and pairs[("A", "B")]["of"] == 2
    assert pairs[("A", "C")]["together"] == 0


def test_treetest(tmp_path, capsys):
    f = tmp_path / "tree.csv"
    f.write_text("p1,T1,direct_success\np2,T1,indirect_success\np3,T1,direct_fail\n")
    task = run(metrics, capsys, "treetest", "--csv", str(f))["tasks"][0]
    assert task["successes"] == 2 and task["direct_successes"] == 1 and task["success"]["label"] == "2 of 3"
