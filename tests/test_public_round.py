"""Run shared protocol checks in a subprocess with the integrated Execute import."""

import json
import math
import os
import statistics
import subprocess
import sys
import unittest
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PublicRound(unittest.TestCase):
    def run_command(self, *args, ok=True):
        p = subprocess.run(
            args,
            cwd=ROOT,
            text=True,
            capture_output=True,
            env={
                **os.environ,
                "PYTHON": sys.executable,
                "PYTHONPATH": "public_core:vendor:.",
                "PYTHONDONTWRITEBYTECODE": "1",
            },
        )
        self.assertEqual(p.returncode == 0, ok, p.stderr[-550:])
        return p.stdout

    def test_reference(self):
        out = self.run_command(
            sys.executable, "-B", "-m", "unittest", "gnn_round.test_round"
        )
        self.assertEqual(out, "")

    def test_native_records(self):
        out = self.run_command("sh", "run.sh", "round", "nativecheck", "--all")
        self.assertEqual(
            [json.loads(s)["verified"] for s in out.splitlines()], [True, True]
        )

    def test_explicit_sample(self):
        for key in ("primary", "second"):
            with self.subTest(study=key):
                self.run_command("sh", "run.sh", "inference", key, ok=False)
                design = json.loads((ROOT / "studies" / key / "freeze.json").read_bytes())
                ledgers = set()
                for sample, filename in (
                    ("registered", f"public-{key}.json"),
                    ("historical", f"{key}.json"),
                    ("validation", f"validation-{key}.json"),
                ):
                    with self.subTest(sample=sample):
                        raw = (ROOT / "evidence" / filename).read_bytes()
                        result = json.loads(
                            self.run_command("sh", "run.sh", "inference", key, "--sample", sample)
                        )
                        ledgers.add(result["ledger"])
                        self.assertEqual(result["sample"], sample)
                        self.assertEqual(result["ledger"], sha256(raw).hexdigest())
                        self.assertEqual(result["study"], design["study"])
                        self.assertEqual(json.loads(raw)["study"], design["study"])
                self.assertEqual(len(ledgers), 3)

    def test_registered_contrasts_use_paired_scores(self):
        phases = ("mechanism", "stress", "restored")
        for key in ("primary", "second"):
            with self.subTest(study=key):
                design = json.loads((ROOT / "studies" / key / "freeze.json").read_bytes())
                data = json.loads((ROOT / "evidence" / f"public-{key}.json").read_bytes())
                self.assertEqual(data["study"], design["study"])
                self.assertEqual(design["orientation"], "min")
                self.assertEqual(design["n"], 512)
                self.assertCountEqual(data["phases"], phases)

                gains = {}
                for phase in phases:
                    rows = data["phases"][phase]["rows"]
                    self.assertEqual(len(rows), design["n"], phase)
                    by_seed = {}
                    for row in rows:
                        seed = row["seed"]
                        self.assertNotIn(seed, by_seed, phase)
                        baseline, proposal = row["scores"]
                        gain = baseline - proposal
                        self.assertAlmostEqual(gain, row["gain"], delta=1e-10)
                        by_seed[seed] = gain
                    gains[phase] = by_seed

                # The registered ledger must preserve the same seed order in every phase.
                seeds = list(gains["mechanism"])
                for phase in phases[1:]:
                    self.assertEqual(list(gains[phase]), seeds, phase)

                for name, later, earlier in (
                    ("shift", "stress", "mechanism"),
                    ("restoration", "restored", "stress"),
                ):
                    differences = [gains[later][seed] - gains[earlier][seed] for seed in seeds]
                    mean, se = data[name]
                    self.assertAlmostEqual(statistics.fmean(differences), mean, delta=1e-10, msg=name)
                    self.assertAlmostEqual(
                        statistics.stdev(differences) / math.sqrt(len(differences)),
                        se,
                        delta=1e-10,
                        msg=name,
                    )

    def test_held_out_contrasts_use_paired_losses_and_the_selected_ledger(self):
        """Check the reference CLI and stored uncertainty without calling its estimator."""
        for key in ("primary", "second"):
            with self.subTest(study=key):
                self.check_held_out_contrasts(key)

    def check_held_out_contrasts(self, key):
        design = json.loads((ROOT / "studies" / key / "freeze.json").read_bytes())
        self.assertEqual(design["orientation"], "min")
        raw = (ROOT / "evidence" / f"validation-{key}.json").read_bytes()
        data = json.loads(raw)
        result = json.loads(
            self.run_command("sh", "run.sh", "inference", key, "--sample", "validation")
        )
        self.assertEqual(result["ledger"], sha256(raw).hexdigest())
        self.assertEqual(result["study"], design["study"])
        fits = result["result"]["results"]
        self.assertCountEqual([fit["phase"] for fit in fits], ["mechanism", "stress"])
        gains = {}
        for fit in fits:
            phase = fit["phase"]
            rows = data["phases"][phase]["rows"]
            losses = {}
            for row in rows:
                baseline, proposal = row["score"]
                # The retained scores and gains are rounded separately to 11 significant digits.
                self.assertAlmostEqual(baseline - proposal, row["gain"], delta=1e-10)
                losses[row["seed"]] = row["gain"]
            self.assertEqual(len(rows), design["n"])
            self.assertEqual(len(losses), len(rows))
            gains[phase] = losses
            wins = sum(value > 0 for value in losses.values())
            losses_count = sum(value < 0 for value in losses.values())
            decisive = wins + losses_count
            self.assertEqual(fit["decisive"], [decisive + 0.5, len(rows) - decisive + 0.5])
            self.assertEqual(fit["conditional"], [wins + 0.5, losses_count + 0.5])

        # Match by seed, not row order. The uncertainty is for within-world
        # changes, not a sum of two independent arm variances.
        self.assertEqual(gains["stress"].keys(), gains["mechanism"].keys())
        shifts = [gain - gains["mechanism"][seed] for seed, gain in gains["stress"].items()]
        self.assertAlmostEqual(statistics.fmean(shifts), data["shift"][0], delta=1e-10)
        self.assertAlmostEqual(
            statistics.stdev(shifts) / math.sqrt(len(shifts)), data["shift"][1], delta=1e-10
        )

    def test_intervention(self):
        out = self.run_command("sh", "run.sh", "round", "smoke", "--all")
        self.assertTrue(
            all(json.loads(line)["development"] for line in out.splitlines())
        )

    def test_kernel_bindings(self):
        for key in ("primary", "second"):
            x = json.loads((ROOT / "evidence" / f"jax-{key}.json").read_bytes())
            self.assertEqual(
                x["kernel"],
                sha256((ROOT / "studies" / key / "jax_policy.py").read_bytes()).hexdigest(),
            )
