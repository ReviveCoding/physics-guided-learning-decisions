"""Regression coverage for independent regeneration of both audit outputs."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from verify_evidence import recompute_audit


class RecomputeAuditTests(unittest.TestCase):
    def test_independent_outputs(self):
        audit = {"n": 223, "passed": True, "checks": {str(i): True for i in range(223)}, "failures": []}
        diagnostics = {"metric": [0.125]}
        with tempfile.TemporaryDirectory() as tmp:
            study = Path(tmp)
            results = study / "results"
            code = study / "code"
            results.mkdir()
            code.mkdir()
            for name, obj in (("v16_audit.json", audit), ("diagnostics.json", diagnostics)):
                (results / name).write_text(json.dumps(obj))
                (code / name).write_text(json.dumps(obj))
            generate = "from pathlib import Path\nfrom shutil import copyfile\n"
            first = "copyfile('code/v16_audit.json', 'results/v16_audit.json')\n"
            second = "copyfile('code/diagnostics.json', 'results/diagnostics.json')\n"
            script = code / "audit.py"
            for body in ("pass", first, second, first + "Path('results/diagnostics.json').write_text('{')",
                         first + second + "raise SystemExit(1)"):
                with self.subTest(body=body):
                    script.write_text(generate + body)
                    with self.assertRaises((ValueError, RuntimeError)):
                        recompute_audit(study)
            script.write_text(generate + first + second)
            self.assertEqual(recompute_audit(study)["checks_passed"], 223)
            self.assertEqual(json.loads((results / "diagnostics.json").read_text()), diagnostics)
