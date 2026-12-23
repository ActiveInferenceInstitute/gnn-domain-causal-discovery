"""Compatibility entry point for gnn_research.test_edition plus upgraded manuscript checks."""

import json
import re
import struct
import sys
import unittest
from pathlib import Path

base = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(base / "vendor"), str(base)]
from gnn_research import test_edition as previous

ROOT = base
PAPER = ROOT / "docs/manuscript"


class ManuscriptTests(previous.ManuscriptTests):
    def test_publication_inputs(self):
        entries = json.loads(
            (PAPER / "figures/figure_registry.json").read_text()
        )["figures"]
        expected_files = [
            "panel-1.png",
            "panel-2.png",
            "panel-3.png",
            "panel-4.png",
            "panel-5.png",
            "panel-6.png",
            "panel-7.png",
            "design-flow.png",
            "sensitivity-forest.png",
            "paired.png",
        ]
        self.assertEqual([row["filename"] for row in entries], expected_files)
        corpus = "\n".join(
            path.read_text() for path in sorted(PAPER.glob("0*.md"))
        )
        chapters = {
            "03_results.md": ["panel-5.png", "panel-6.png", "panel-7.png", "sensitivity-forest.png"],
            "02_methods.md": ["design-flow.png"],
            "04_discussion.md": ["paired.png"],
        }
        for row in entries:
            figure = PAPER / "figures" / row["filename"]
            self.assertTrue(figure.is_file(), row["filename"])
            self.assertGreater(figure.stat().st_size, 3000, row["filename"])
            caption = row["caption"].strip().replace("\n", " ")
            alt = row["metadata"]["alt_text"]
            self.assertTrue(caption)
            self.assertTrue(alt)
            self.assertIn(row["label"], corpus)
            self.assertIn(caption, corpus)
            self.assertIn(alt, corpus)
            self.assertGreaterEqual(
                struct.unpack(">I", figure.read_bytes()[16:20])[0], 1800
            )
            for chapter, names in chapters.items():
                if row["filename"] in names:
                    text = (PAPER / chapter).read_text()
                    self.assertIn(row["label"], text)
                    self.assertIn(caption, text)
                    self.assertIn(alt, text)
        cover = PAPER / "figures/cover.png"
        self.assertTrue(cover.is_file())
        self.assertGreaterEqual(struct.unpack(">I", cover.read_bytes()[16:20])[0], 1800)
        publication = json.loads((ROOT / "publication.json").read_bytes())
        config = (PAPER / "config.yaml").read_text()
        self.assertIn(publication["alt"], config)
        self.assertIn("release_status: published", config)
        self.assertIn("doi: " + publication["doi"], config)

    def test_formal_and_equation_references(self):
        text = "\n".join(
            path.read_text() for path in sorted(PAPER.glob("0*.md"))
        )
        labels = re.findall(
            r"#((?:def|prop|lem|ex|claim|ax|cor|thm|rem|eq|fig|tbl):[\w-]+)", text
        )
        refs = re.findall(
            r"@((?:def|prop|lem|ex|claim|ax|cor|thm|rem|eq|fig|tbl):[\w-]+)", text
        )
        self.assertEqual(len(labels), len(set(labels)))
        for label in set(labels):
            self.assertGreaterEqual(refs.count(label), 1, label)
        expected_blocks = {
            "def:campaign-compliance",
            "def:oriented-paired-gain",
            "def:first-stage-guard",
            "prop:causal-adaptive-history",
            "prop:causal-separating-witness",
            "prop:fair-audit-odds",
            "prop:brier-boundary",
            "prop:first-stage-boundary",
            "ex:chain-fork-witness",
        }
        self.assertTrue(expected_blocks <= set(labels), expected_blocks - set(labels))
        self.assertEqual(len([label for label in labels if label.startswith("eq:")]), 13)
        body = "\n".join(
            (PAPER / name).read_text()
            for name in (
                "00_abstract.md",
                "01_introduction.md",
                "02_methods.md",
                "03_results.md",
                "04_discussion.md",
                "05_reproducibility.md",
            )
        )
        self.assertIsNone(
            re.search(
                r"\b(?:Definition|Proposition|Theorem|Lemma|Corollary|Example|Remark|Axiom|Claim)\s+\d+\b",
                body,
            )
        )
        self.assertIsNone(re.search(r"\\tag\{|\\nonumber|\\notag", body))


if __name__ == "__main__":
    unittest.main()
