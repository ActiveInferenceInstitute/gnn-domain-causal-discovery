"""Compatibility entry point for gnn_research.test_edition plus upgraded manuscript checks."""

import json
import re
import struct
import sys
import unittest
from base64 import b64decode
from hashlib import sha256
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

    def test_retained_offline_edition(self):
        from scripts.number_equations import DISPLAY
        from scripts.offline import Audit, digest

        def normalized(text):
            return " ".join(text.split())

        class FigureAudit(Audit):
            def __init__(self):
                super().__init__()
                self.images = []
                self.figure = None
                self.captions = {}
                self.caption = None
                self.equation = None
                self.math = None
                self.displays = {}
                self.annotations = {}
                self.annotation = None
                self.byline = []
                self.in_byline = False
                self.contact = None
                self.contact_text = []
                self.in_contact = False

            def handle_starttag(self, tag, attrs):
                super().handle_starttag(tag, attrs)
                attributes = dict(attrs)
                target = attributes.get("id", "")
                if tag == "base":
                    raise ValueError("Offline fragment links must stay in this document")
                if "srcset" in attributes or tag == "source":
                    raise ValueError("Offline figures require a single embedded source")
                if tag == "figure":
                    self.figure = attributes["id"]
                elif tag == "figcaption":
                    if self.figure in self.captions:
                        raise ValueError(f"Repeated caption for {self.figure}")
                    self.caption = []
                elif tag == "div" and attributes.get("class") == "author":
                    self.in_byline = True
                elif self.in_byline and tag == "a":
                    href = attributes.get("href", "")
                    if href.startswith("mailto:"):
                        self.in_contact = True
                        self.contact = href
                elif tag == "span" and target.startswith("eq:"):
                    self.equation = target[3:]
                elif tag == "math" and self.equation and attributes.get("display") == "block":
                    if self.equation in self.displays:
                        raise ValueError(f"Repeated display for {self.equation}")
                    self.math = []
                elif tag == "annotation" and self.math is not None:
                    # Only the numbered display's own annotation can attest its source.
                    self.finish_equation()
                    if attributes.get("encoding") == "application/x-tex":
                        self.annotation = []
                        self.annotations[self.equation] = self.annotation
                if tag != "img":
                    return
                alt = normalized(attributes["alt"])
                if not alt:
                    raise ValueError("Blank illustration description")
                src = attributes.get("src", "")
                prefix = "data:image/png;base64,"
                if not src.startswith(prefix):
                    raise ValueError(f"Expected an embedded PNG for {alt!r}")
                png = b64decode(src.removeprefix(prefix), validate=True)
                self.images.append((self.figure, sha256(png).hexdigest(), alt))

            def handle_data(self, data):
                if self.in_byline:
                    self.byline.append(data)
                if self.in_contact:
                    self.contact_text.append(data)
                if self.caption is not None:
                    self.caption.append(data)
                if self.math is not None:
                    self.math.append(data)
                if self.annotation is not None:
                    self.annotation.append(data)

            def finish_equation(self):
                if self.math is not None:
                    self.displays[self.equation] = "".join("".join(self.math).split())
                    self.math = None

            def handle_endtag(self, tag):
                if tag == "div":
                    self.in_byline = False
                elif tag == "a":
                    self.in_contact = False
                elif tag == "figcaption":
                    self.captions[self.figure] = normalized("".join(self.caption))
                    self.caption = None
                elif tag == "figure":
                    self.figure = None
                elif tag == "math":
                    self.finish_equation()
                elif tag == "annotation":
                    self.annotation = None
                elif tag == "span":
                    self.equation = None

        edition = ROOT / "paper"
        receipt = json.loads((edition / "receipt.json").read_bytes())
        document = (edition / "gnn-domain-causal-discovery.html").read_bytes()
        self.assertEqual(sha256(document).hexdigest(), receipt["offline_sha256"])
        self.assertEqual(
            digest(edition / "gnn-domain-causal-discovery.pdf"), receipt["pdf_sha256"]
        )
        publication = json.loads((ROOT / "publication.json").read_bytes())
        self.assertEqual(receipt["manuscript_doi"], publication["doi"])
        audit = FigureAudit()
        audit.feed(document.decode("utf-8"))
        audit.close()
        self.assertEqual(audit.contact, "mailto:" + receipt["contact"])
        self.assertEqual(normalized("".join(audit.contact_text)), receipt["contact"])
        self.assertEqual(re.findall(r"\bDOI\s+(\S+)", "".join(audit.byline)), [publication["doi"]])

        # The four introductory plates (00a–00d) precede numbered chapters.
        source = "\n".join(p.read_text() for p in sorted(PAPER.glob("0*.md")))
        displays = DISPLAY.findall(source)
        numbers = {key: str(i) for i, (_, key) in enumerate(displays, 1)}
        self.assertEqual(receipt["numbered_equations"], numbers)
        self.assertEqual(audit.displays.keys(), numbers.keys())
        for body, label in displays:
            text = audit.displays[label]
            suffix = f"({numbers[label]})"
            self.assertTrue(text.endswith(suffix) and len(text) > len(suffix), label)
            expected_tex = body + r" \qquad{" + suffix + "}"
            self.assertEqual(
                normalized("".join(audit.annotations[label])), normalized(expected_tex), label
            )
        # An empty fragment links to the top of the page, not to an element ID.
        self.assertEqual(
            audit.links - audit.labels - {""}, set(), "Unresolved fragment targets"
        )
        counts = {
            "figures": audit.figures,
            "mathml": audit.maths,
            "internal_links": len(audit.links),
        }
        self.assertEqual(counts, {field: receipt[field] for field in counts})

        figures = PAPER / "figures"
        entries = json.loads((figures / "figure_registry.json").read_bytes())["figures"]
        order = re.findall(r"#(fig:[\w-]+)", source)
        self.assertEqual(list(audit.captions), order)
        expected = [(None, digest(figures / "cover.png"), normalized(publication["alt"]))]
        for row in entries:
            label = row["label"]
            image = digest(figures / row["filename"])
            expected.append((label, image, normalized(row["metadata"]["alt_text"])))
        captions = {row["label"]: normalized(row["caption"]) for row in entries}
        for number, label in enumerate(order, 1):
            self.assertEqual(audit.captions[label], f"Figure {number}: {captions[label]}")
        self.assertCountEqual(audit.images, expected)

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
