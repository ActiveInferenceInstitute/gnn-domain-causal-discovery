"""Render the registered figures, graphical abstract, plates, registry and config from evidence JSON."""

from __future__ import annotations

import json
import math
import re
import shutil
import statistics
from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import yaml
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "docs/manuscript"
FIG = PAPER / "figures"
SPEC = json.loads((ROOT / "scripts/edition.json").read_bytes())

INK = "#102D42"
MUTED = "#465D70"
RULE = "#CCD7DE"
PAPERWHITE = "#FFFFFF"
ACCENT = SPEC["color"]
LIGHT = SPEC["light"]
TEAL = "#006E69"
ORANGE = "#AE4B16"
GRID = "#E3EAEE"


def load(rel: str):
    return json.loads((ROOT / rel).read_bytes())


def fmt(value: float, digits: int = 3, sign: bool = False) -> str:
    pattern = f"{{:+.{digits}f}}" if sign else f"{{:.{digits}f}}"
    return pattern.format(value).replace("-", "−")


def fmtg(value: float, digits: int = 5) -> str:
    return f"{value:.{digits}g}".replace("-", "−")


def mean_se(values: list[float]) -> tuple[float, float]:
    mean = statistics.fmean(values)
    se = statistics.stdev(values) / math.sqrt(len(values)) if len(values) > 1 else 0.0
    return mean, se


def save(fig, name: str, min_width: int = 1800, min_height: int = 650) -> None:
    """Save a deterministic white-background RGB PNG and verify the structural floor."""
    path = FIG / name
    fig.savefig(path, facecolor=PAPERWHITE, dpi=fig.get_dpi())
    plt.close(fig)
    with Image.open(path) as im:
        rgb = im.convert("RGB")
    if rgb.size[0] < min_width or rgb.size[1] < min_height:
        raise ValueError(f"Figure too small: {name} {rgb.size}")
    if rgb.getpixel((0, 0)) != (255, 255, 255):
        raise ValueError(f"White corner expected: {name}")
    if rgb.getcolors(250000) is None:
        rgb = rgb.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
    rgb.save(path, format="PNG")


def style_axes(ax, xgrid: bool = True, ygrid: bool = False) -> None:
    for spine in ("top", "right", "left"):
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color(RULE)
    ax.tick_params(axis="both", length=0, labelsize=12, colors=INK)
    if xgrid:
        ax.grid(axis="x", color=GRID, linewidth=1)
    if ygrid:
        ax.grid(axis="y", color=GRID, linewidth=1)
    ax.set_axisbelow(True)


def rule(fig, y: float, x0: float = 0.045, x1: float = 0.955, color: str = RULE, lw: float = 1.4) -> None:
    fig.add_artist(Line2D([x0, x1], [y, y], transform=fig.transFigure, color=color, linewidth=lw))


def wrapped(text: str, width: int) -> list[str]:
    lines: list[str] = [""]
    for word in text.split():
        trial = (lines[-1] + " " + word).strip()
        if len(trial) > width and lines[-1]:
            lines.append(word)
        else:
            lines[-1] = trial
    return lines


# ---------------------------------------------------------------------------
# Graphical cover (data-bound graphical abstract)
# ---------------------------------------------------------------------------


def draw_dag(ax, study: str) -> None:
    """Draw a small accessible mechanism schematic using evidence-derived labels."""
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    def node(x, y, label, color, dashed=False, radius=0.075):
        circle = plt.Circle(
            (x, y),
            radius,
            facecolor=PAPERWHITE,
            edgecolor=color,
            linewidth=2.2,
            linestyle="--" if dashed else "-",
            zorder=3,
        )
        ax.add_patch(circle)
        ax.text(x, y, label, ha="center", va="center", fontsize=11.5, color=INK, weight="bold", zorder=4)

    def arrow(x0, y0, x1, y1, color=MUTED, dashed=False):
        ax.add_patch(
            FancyArrowPatch(
                (x0, y0),
                (x1, y1),
                arrowstyle="-|>",
                mutation_scale=11,
                linewidth=1.8,
                color=color,
                linestyle="--" if dashed else "-",
                shrinkA=15,
                shrinkB=15,
                zorder=2,
            )
        )

    if study == "primary":
        ax.text(0.01, 0.78, "Chain", fontsize=10.5, color=MUTED, va="center")
        node(0.22, 0.78, "X", ACCENT)
        node(0.50, 0.78, "Y", ACCENT)
        node(0.78, 0.78, "Z", ACCENT)
        arrow(0.22, 0.78, 0.50, 0.78)
        arrow(0.50, 0.78, 0.78, 0.78)
        ax.text(0.01, 0.28, "Fork", fontsize=10.5, color=MUTED, va="center")
        node(0.22, 0.28, "X", TEAL)
        node(0.50, 0.28, "Y", TEAL)
        node(0.78, 0.28, "Z", TEAL)
        arrow(0.50, 0.28, 0.22, 0.28, TEAL)
        arrow(0.50, 0.28, 0.78, 0.28, TEAL)
        ax.text(0.50, 0.05, "attempt set Y=1 · noisy audit A", ha="center", fontsize=9.5, color=MUTED)
    else:
        node(0.17, 0.78, "U", ORANGE, dashed=True)
        node(0.15, 0.22, "Z", TEAL)
        node(0.48, 0.22, "D", TEAL)
        node(0.82, 0.22, "Y", TEAL)
        arrow(0.15, 0.22, 0.48, 0.22, TEAL)
        arrow(0.48, 0.22, 0.82, 0.22, TEAL)
        arrow(0.17, 0.78, 0.44, 0.30, ORANGE, dashed=True)
        arrow(0.20, 0.78, 0.77, 0.30, ORANGE, dashed=True)
        ax.text(0.17, 0.94, "U hidden", ha="center", fontsize=9.5, color=ORANGE)
        ax.text(0.15, 0.04, "Z random", ha="center", fontsize=9.5, color=MUTED)
        ax.text(0.48, 0.04, "D receipt", ha="center", fontsize=9.5, color=MUTED)
        ax.text(0.82, 0.04, "Y outcome", ha="center", fontsize=9.5, color=MUTED)


def cover(record) -> None:
    pub = load("evidence/public-summary.json")["studies"]
    fig = plt.figure(figsize=(12.2, 7.6), dpi=170, facecolor=PAPERWHITE)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.plot([0.045, 0.955], [0.952, 0.952], color=ACCENT, linewidth=3.0)
    ax.text(0.045, 0.988, f"GNN  /  {SPEC['series'].upper()}", fontsize=11.2, color=ACCENT, weight="bold", va="top")
    ax.text(0.955, 0.988, f"PAPER {SPEC['id']}  ·  {record['version']}", fontsize=10.5, color=MUTED, ha="right", va="top")
    ax.text(0.045, 0.925, "When do compliance records help,", fontsize=23.5, color=INK, weight="bold", va="top")
    ax.text(0.045, 0.878, "and when do they mislead?", fontsize=23.5, color=ACCENT, weight="bold", va="top")
    ax.text(
        0.045,
        0.831,
        "Two linked paired studies show when a noisy compliance record and an encouragement instrument help, and when they reverse.",
        fontsize=11.5,
        color=MUTED,
        va="top",
    )
    ax.plot([0.5, 0.5], [0.225, 0.800], color=RULE, linewidth=1.2)

    p_mech = pub["primary"]["phases"]["mechanism"]
    p_stress = pub["primary"]["phases"]["stress"]
    s_mech = pub["second"]["phases"]["mechanism"]
    s_stress = pub["second"]["phases"]["stress"]
    for x0, title, color in (
        (0.045, "STUDY I  ·  AUDIT-CONDITIONED CAUSAL DISCOVERY", ACCENT),
        (0.525, "STUDY II  ·  ENCOURAGEMENT UNDER CONFOUNDING", TEAL),
    ):
        ax.text(x0, 0.795, title, fontsize=10.1, color=color, weight="bold", va="top")

    draw_dag(fig.add_axes([0.055, 0.605, 0.38, 0.125]), "primary")
    draw_dag(fig.add_axes([0.535, 0.605, 0.38, 0.125]), "second")

    def se_text(se: float) -> str:
        return f"{se:.6f}" if se < 0.001 else f"{se:.5f}"

    def stat_block(x, label, y, gain, se, lo, hi, color, unit_text):
        sign = "+" if gain >= 0 else "−"
        ax.text(x, y, label, fontsize=10.8, color=MUTED, weight="bold", va="top")
        ax.text(x, y - 0.040, f"{sign}{abs(gain):.5f}", fontsize=21.0, color=color, weight="bold", va="top")
        ax.text(x + 0.205, y - 0.015, f"SE {se_text(abs(se))}", fontsize=10.6, color=INK, weight="bold", va="top")
        ax.text(x + 0.205, y - 0.043, f"95% CI [{fmt(lo, 4)}, {fmt(hi, 4)}]", fontsize=9.2, color=MUTED, va="top")
        ax.text(x + 0.205, y - 0.069, unit_text, fontsize=8.8, color=MUTED, va="top")

    stat_block(0.045, "Mechanism", 0.570, p_mech["gain"][0], p_mech["gain"][1], p_mech["gain"][0] - 1.96 * p_mech["gain"][1], p_mech["gain"][0] + 1.96 * p_mech["gain"][1], TEAL, "graph misclassification loss per campaign")
    stat_block(0.045, "Stress (primary)", 0.435, p_stress["gain"][0], p_stress["gain"][1], p_stress["gain"][0] - 1.96 * p_stress["gain"][1], p_stress["gain"][0] + 1.96 * p_stress["gain"][1], ORANGE, "graph misclassification loss per campaign")
    stat_block(0.525, "Mechanism", 0.570, s_mech["gain"][0], s_mech["gain"][1], s_mech["gain"][0] - 1.96 * s_mech["gain"][1], s_mech["gain"][0] + 1.96 * s_mech["gain"][1], ORANGE, "squared effect error per sample")
    stat_block(0.525, "Stress (primary)", 0.435, s_stress["gain"][0], s_stress["gain"][1], s_stress["gain"][0] - 1.96 * s_stress["gain"][1], s_stress["gain"][0] + 1.96 * s_stress["gain"][1], TEAL, "squared effect error per sample")

    def strip(rect, rows, bounds, ticks, labels=None):
        axes = fig.add_axes(rect)
        axes.set_facecolor(PAPERWHITE)
        axes.axvline(0, color=MUTED, linewidth=1.0)
        for j, (gain, se, color) in enumerate(rows):
            y = 1 - j
            axes.errorbar(
                [gain],
                [y],
                xerr=[1.96 * se],
                fmt="o" if gain >= 0 else "s",
                color=color,
                ecolor=color,
                elinewidth=2.0,
                capsize=3.5,
                markersize=5.8,
            )
            if labels:
                text, tx, ha = labels[j]
                axes.text(
                    tx,
                    y,
                    text,
                    fontsize=7.0,
                    color=color,
                    weight="bold",
                    ha=ha,
                    va="center",
                    bbox=dict(facecolor=PAPERWHITE, edgecolor="none", pad=0.8),
                    zorder=6,
                )
        axes.set_xlim(*bounds)
        axes.set_ylim(-0.45, 1.45)
        axes.set_yticks([])
        axes.set_xticks(ticks, [fmt(t, 2) if abs(t) < 1 else fmt(t, 1) for t in ticks])
        axes.tick_params(axis="x", labelsize=7.8, colors=MUTED, length=0, pad=2)
        for spine in ("top", "right", "left"):
            axes.spines[spine].set_visible(False)
        axes.spines["bottom"].set_color(RULE)
        axes.grid(axis="x", color=GRID, linewidth=0.8)
        axes.set_axisbelow(True)

    strip([0.08, 0.290, 0.345, 0.058], [(p_mech["gain"][0], p_mech["gain"][1], TEAL), (p_stress["gain"][0], p_stress["gain"][1], ORANGE)], (-0.06, 0.12), (-0.05, 0.0, 0.05, 0.10))
    strip(
        [0.56, 0.290, 0.345, 0.058],
        [(s_mech["gain"][0], s_mech["gain"][1], ORANGE), (s_stress["gain"][0], s_stress["gain"][1], TEAL)],
        (-0.01, 0.27),
        (0.0, 0.1, 0.2),
        labels=[
            (f"mechanism {'−' if s_mech['gain'][0] < 0 else '+'}{abs(s_mech['gain'][0]):.5f}", 0.012, "left"),
            (f"stress {'−' if s_stress['gain'][0] < 0 else '+'}{abs(s_stress['gain'][0]):.5f}", 0.236, "right"),
        ],
    )
    ax.text(0.045, 0.262, f"n = {p_mech['n']} paired worlds per contrast · positive favors the proposed policy", fontsize=9.0, color=MUTED, va="top")
    ax.text(0.525, 0.262, f"n = {s_mech['n']} paired worlds per contrast · positive favors the proposed policy", fontsize=9.0, color=MUTED, va="top")

    rule(fig, 0.222, 0.045, 0.955, RULE, 1.0)
    p_restored = pub["primary"]["phases"]["restored"]
    p_restoration = pub["primary"]["restoration"]
    s_restored = pub["second"]["phases"]["restored"]
    s_restoration = pub["second"]["restoration"]
    ax.text(0.045, 0.202, f"Restoring audit accuracy: gain moves {fmt(p_stress['gain'][0], 5)} to {fmt(p_restored['gain'][0], 5)}", fontsize=10.0, color=INK, va="top")
    ax.text(0.045, 0.174, f"(change {fmt(p_restoration[0], 4, sign=True)}, SE {fmt(p_restoration[1], 5)}).", fontsize=10.0, color=MUTED, va="top")
    ax.text(0.525, 0.202, f"Removing outcome confounding: gain moves {fmt(s_stress['gain'][0], 5)} to {fmt(s_restored['gain'][0], 5)}", fontsize=10.0, color=INK, va="top")
    ax.text(0.525, 0.174, f"(change {fmt(s_restoration[0], 4, sign=True)}, SE {fmt(s_restoration[1], 5)}).", fontsize=10.0, color=MUTED, va="top")
    ax.text(0.045, 0.132, "Scope: synthetic paired worlds only, conditional on the stated channel, exclusion and homogeneity assumptions; no field validation is claimed.", fontsize=9.4, color=MUTED, va="top")
    ax.text(0.045, 0.094, f"Source: evidence/public-summary.json, exploratory/primary.json, exploratory/second.json · Paper {SPEC['id']} · DOI {record['doi']}", fontsize=8.9, color=MUTED, va="top")
    save(fig, "cover.png")
    shutil.copyfile(FIG / "cover.png", ROOT / "output/figures/cover.png")


# ---------------------------------------------------------------------------
# Frontmatter plates (panels 1-4)
# ---------------------------------------------------------------------------


def plate_frame(index: int, heading: str, title: str, unit: str, takeaway: str, footnote: str):
    fig = plt.figure(figsize=(11.25, 8.0), dpi=160, facecolor=PAPERWHITE)
    fig.add_artist(Line2D([0.045, 0.955], [0.947, 0.947], transform=fig.transFigure, color=ACCENT, linewidth=3.2))
    fig.text(0.045, 0.972, f"GNN  /  {SPEC['series'].upper()}", fontsize=10.5, color=ACCENT, weight="bold", va="top")
    fig.text(0.955, 0.972, f"PLATE {index:02d}  /  04  ·  PAPER {SPEC['id']}", fontsize=10.5, color=INK, ha="right", va="top")
    fig.text(0.045, 0.903, heading, fontsize=19.5, color=INK, weight="bold", va="top")
    fig.text(0.045, 0.846, f"Unit: {unit}", fontsize=12.8, color=ACCENT, weight="bold", va="top")
    fig.add_artist(Line2D([0.045, 0.955], [0.218, 0.218], transform=fig.transFigure, color=RULE, linewidth=1.2))
    fig.text(0.045, 0.190, "TAKEAWAY", fontsize=10.5, color=ACCENT, weight="bold", va="top")
    takeaway_lines = wrapped(takeaway, 114)
    if len(takeaway_lines) > 2:
        raise ValueError(f"Plate {index} takeaway too long: {len(takeaway_lines)} lines")
    for i, line in enumerate(takeaway_lines):
        fig.text(0.045, 0.153 - i * 0.035, line, fontsize=11.9, color=INK, va="top")
    footnote_lines = wrapped(footnote, 148)
    if len(footnote_lines) > 2:
        raise ValueError(f"Plate {index} footnote too long: {len(footnote_lines)} lines")
    for i, line in enumerate(footnote_lines):
        fig.text(0.045, 0.056 - i * 0.025, line, fontsize=9.1, color=MUTED, va="top")
    ax = fig.add_axes([0.195, 0.275, 0.745, 0.525])
    return fig, ax


def plate1() -> dict:
    pilot = load("evidence/pilot.json")
    ci = pilot["conditioning_intervention"]
    labels = ["Chain · observe", "Chain · set Y=1", "Fork · observe", "Fork · set Y=1"]
    keys = [("chain", "conditional"), ("chain", "intervention"), ("fork", "conditional"), ("fork", "intervention")]
    vals = [float(Fraction(ci[g][k])) for g, k in keys]
    fracs = [ci[g][k] for g, k in keys]
    fig, ax = plate_frame(
        1,
        "A hard intervention separates chain from fork",
        "",
        "P(X = 1) · exact fixture law",
        "Observation leaves chain and fork indistinguishable at 7/8. Setting Y = 1 moves only the chain prediction to 1/2, creating a 3/8 gap in the X-marginal readout.",
        "Exact probability law of the fixture; no sampling error. Fork strength q = 7/8 on the shared edge; seeds 0–9 are not needed for this panel.",
    )
    y = list(range(len(labels)))[::-1]
    colors = [MUTED, ACCENT, MUTED, TEAL]
    markers = ["o", "D", "o", "D"]
    for yi, v, color, marker in zip(y, vals, colors, markers):
        ax.hlines(yi, 0, v, color=color, linewidth=3, alpha=0.90)
        ax.plot([v], [yi], marker=marker, markersize=10, color=color, markerfacecolor=PAPERWHITE if marker == "o" else color, markeredgewidth=2)
        ax.text(v + 0.018, yi, f"{fmt(v, 3)} ({[f for f in [fracs[y.index(yi)]]][0]})", fontsize=11.8, color=INK, va="center", weight="bold")
    ax.set_yticks(y, labels, fontsize=12.5)
    ax.set_xlim(0, 1.16)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0], ["0", "0.25", "0.50", "0.75", "1.00"])
    ax.set_xlabel("P(X = 1)", fontsize=12.5, color=INK, labelpad=8)
    style_axes(ax)
    ax.annotate("", xy=(0.95, y[1] + 0.30), xytext=(0.95, y[2] - 0.30), arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=1.5))
    ax.text(0.97, (y[1] + y[2]) / 2, "gap\n3/8 = 0.375", fontsize=10.8, color=ORANGE, va="center", ha="left")
    save(fig, "panel-1.png")
    gap = Fraction(ci["fork"]["intervention"]) - Fraction(ci["chain"]["intervention"])
    return {
        "filename": "panel-1.png",
        "caption": f"Chain and fork share passive P(X = 1) = {ci['chain']['conditional']}, while an attempt to set Y = 1 changes only the chain prediction to {ci['chain']['intervention']}, leaving a {gap} gap in the X-marginal readout.",
        "label": "fig:panel1",
        "alt": f"Horizontal lollipop chart of P(X = 1): Chain observe {fmt(vals[0], 3)} ({fracs[0]}), Chain set Y=1 {fmt(vals[1], 3)} ({fracs[1]}), Fork observe {fmt(vals[2], 3)} ({fracs[2]}), Fork set Y=1 {fmt(vals[3], 3)} ({fracs[3]}); chain-fork intervention gap {float(gap):.3f} ({gap}); exact fixture law, no sampling error.",
        "heading": "A hard intervention separates chain from fork",
    }


def plate2() -> dict:
    pilot = load("evidence/pilot.json")
    ent = pilot["exact_terminal_entropy_nats"]
    histories = pilot["exact_passive_histories"]
    differences = pilot["exact_first_choice_differences"]
    labels = ["Random", "Greedy", "Lookahead"]
    vals = [ent["random"], ent["greedy"], ent["lookahead"]]
    fig, ax = plate_frame(
        2,
        "Greedy and two-step design tie on exact terminal entropy",
        "",
        "expected terminal entropy (nats) · lower is better",
        f"Greedy and two-step lookahead attain the same exact expected terminal entropy, {ent['greedy']:.5f} nats, below random acquisition at {ent['random']:.5f} nats. Two-step search adds no expected entropy reduction over greedy in this fixture.",
        f"Exact calculation under the uniform fixture prior. All {histories} two-observation passive histories gave the same first action for greedy and lookahead ({differences} of {histories} differed).",
    )
    y = [2, 1, 0]
    colors = [MUTED, ACCENT, TEAL]
    markers = ["o", "s", "D"]
    for yi, v, color, marker in zip(y, vals, colors, markers):
        ax.hlines(yi, 0, v, color=color, linewidth=3.2, alpha=0.9)
        ax.plot([v], [yi], marker=marker, markersize=10, color=color, markerfacecolor=color)
        ax.text(v + 0.012, yi, fmt(v, 5), fontsize=12.3, color=INK, va="center", weight="bold")
    ax.set_yticks(y, labels, fontsize=13)
    ax.set_xlim(0, 1.02)
    ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0], ["0", "0.2", "0.4", "0.6", "0.8", "1.0"])
    ax.set_xlabel("expected terminal entropy (nats)", fontsize=12.5, color=INK, labelpad=8)
    style_axes(ax)
    gain = ent["random"] - ent["greedy"]
    ax.annotate("", xy=(ent["random"], 2.28), xytext=(ent["greedy"], 1.72), arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.5, connectionstyle="arc3,rad=-0.2"))
    ax.text(0.915, 2.30, f"random − greedy = {fmt(gain, 5)} nats", fontsize=10.9, color=ORANGE, ha="right", va="center")
    ax.text(0.99, 0.45, "exact tie: greedy = lookahead", fontsize=10.6, color=MUTED, va="center", ha="right")
    save(fig, "panel-2.png")
    return {
        "filename": "panel-2.png",
        "caption": f"Under the fixture prior, greedy and two-step lookahead attain the same exact expected terminal entropy, {ent['greedy']:.5f} nats, below random acquisition at {ent['random']:.5f} nats; lower entropy is preferred.",
        "label": "fig:panel2",
        "alt": f"Horizontal lollipop chart of exact expected terminal entropy in nats: Random {ent['random']:.5f}, Greedy {ent['greedy']:.5f}, Lookahead {ent['lookahead']:.5f}; exact fixture calculation over {histories} passive histories, {differences} of {histories} first actions differed; lower is better.",
        "heading": "Greedy and two-step design tie on exact terminal entropy",
    }


def pilot_metric(metric: str):
    pilot = load("evidence/pilot.json")
    episodes = [e for e in pilot["episodes"] if e["in_family"]]
    result = {}
    for policy in ("random", "greedy", "lookahead"):
        values = [e["policies"][policy]["scores"][metric] for e in episodes]
        result[policy] = mean_se(values)
    diffs = [
        e["policies"]["greedy"]["scores"][metric] - e["policies"]["random"]["scores"][metric]
        for e in episodes
    ]
    exact = {
        policy: sum(e["policies"][policy]["scores"]["exact_match"] for e in episodes)
        for policy in ("random", "greedy", "lookahead")
    }
    return result, mean_se(diffs), exact, len(episodes)


def plate3() -> dict:
    stats, diff, exact, n = pilot_metric("heldout_cross_entropy_nats")
    labels = ["Random", "Greedy", "Lookahead"]
    policies = ["random", "greedy", "lookahead"]
    r_mean, g_mean, l_mean = (stats[p][0] for p in policies)
    diff_mean, diff_se = diff
    fig, ax = plate_frame(
        3,
        "Greedy and lookahead lower mean held-out loss",
        "",
        "held-out interventional loss (nats) · lower is better",
        f"Across {n} in-family episodes, greedy and lookahead reach the same mean held-out loss, {g_mean:.4f} nats versus {r_mean:.4f} nats for random; the paired difference is {diff_mean:.5f} nats (SE {diff_se:.5f}), so the pilot contrast is imprecise.",
        f"n = {n} in-family episodes (seeds 0–9 × chain, fork, collider). Whiskers span 1.96 standard errors; x-axis zoomed. Mean over evaluator scores of terminal posteriors.",
    )
    y = [2, 1, 0]
    colors = [MUTED, ACCENT, TEAL]
    markers = ["o", "s", "D"]
    for yi, pol, color, marker in zip(y, policies, colors, markers):
        mean, se = stats[pol]
        ax.errorbar([mean], [yi], xerr=[1.96 * se], fmt=marker, color=color, ecolor=color, elinewidth=2.2, capsize=4.5, markersize=10)
        ax.text(mean, yi + 0.24, f"{fmt(mean, 4)} ± {fmt(1.96 * se, 4)}", fontsize=11.1, color=INK, va="center", ha="center", weight="bold")
    ax.set_yticks(y, labels, fontsize=13)
    ax.set_xlim(1.15, 1.25)
    ax.set_xticks([1.15, 1.175, 1.20, 1.225], ["1.15", "1.175", "1.20", "1.225"])
    ax.set_xlabel("mean held-out interventional loss (nats)", fontsize=12.5, color=INK, labelpad=8)
    style_axes(ax)
    ax.text(1.248, 2.70, f"paired greedy − random = {fmt(diff[0], 5)} nats (SE {fmt(diff[1], 5)})", fontsize=10.1, color=ORANGE, ha="right", va="center")
    ax.text(1.248, -0.52, f"exact graph matches: greedy and lookahead {exact['greedy']}/{n} · random {exact['random']}/{n}", fontsize=9.9, color=MUTED, ha="right", va="center")
    ax.set_ylim(-0.82, 2.95)
    save(fig, "panel-3.png")
    return {
        "filename": "panel-3.png",
        "caption": f"Across {n} in-family pilot episodes (seeds 0 to 9 times three graphs), mean held-out interventional loss is {r_mean:.4f} nats for random, {g_mean:.4f} nats for greedy and {l_mean:.4f} nats for lookahead; the paired greedy-minus-random difference is {diff_mean:.5f} nats (paired SE {diff_se:.5f}).",
        "label": "fig:panel3",
        "alt": f"Point and error-bar chart of mean held-out interventional loss in nats across {n} in-family pilot episodes: Random {r_mean:.4f}, Greedy {g_mean:.4f}, Lookahead {l_mean:.4f}; whiskers span 1.96 standard errors; paired greedy-minus-random difference {diff_mean:.5f} (SE {diff_se:.5f}); lower is better.",
        "heading": "Greedy and lookahead lower mean held-out loss",
    }


def plate4() -> dict:
    stats, diff, exact, n = pilot_metric("directed_edge_errors")
    labels = ["Random", "Greedy", "Lookahead"]
    policies = ["random", "greedy", "lookahead"]
    r_mean, g_mean, l_mean = (stats[p][0] for p in policies)
    diff_mean, diff_se = diff
    fig, ax = plate_frame(
        4,
        "Greedy and lookahead reduce directed edge errors",
        "",
        "directed edge errors (edges) · lower is better",
        f"Across {n} in-family episodes, mean directed edge errors fall from {r_mean:g} edges for random to {g_mean:.4f} edges for greedy and lookahead; exact graph matches rise from {exact['random']}/{n} to {exact['greedy']}/{n}. A reversed arrow counts twice.",
        f"n = {n} in-family episodes (seeds 0–9 × chain, fork, collider). Whiskers span 1.96 standard errors; edge error is the symmetric difference between estimated and true arrow sets.",
    )
    y = [2, 1, 0]
    colors = [MUTED, ACCENT, TEAL]
    markers = ["o", "s", "D"]
    for yi, pol, color, marker in zip(y, policies, colors, markers):
        mean, se = stats[pol]
        ax.hlines(yi, 0, mean, color=color, linewidth=3.2, alpha=0.85)
        ax.errorbar([mean], [yi], xerr=[1.96 * se], fmt=marker, color=color, ecolor=color, elinewidth=2.2, capsize=4.5, markersize=10)
        ax.text(mean, yi + 0.24, f"{fmt(mean, 4)} ± {fmt(1.96 * se, 4)}", fontsize=11.1, color=INK, va="center", ha="center", weight="bold")
    ax.set_yticks(y, labels, fontsize=13)
    ax.set_xlim(0, 2.1)
    ax.set_xticks([0, 0.5, 1.0, 1.5, 2.0], ["0", "0.5", "1.0", "1.5", "2.0"])
    ax.set_xlabel("mean directed edge errors (edges)", fontsize=12.5, color=INK, labelpad=8)
    style_axes(ax)
    ax.text(2.08, 2.70, f"paired greedy − random = {fmt(diff[0], 4)} edges (SE {fmt(diff[1], 4)})", fontsize=10.1, color=ORANGE, ha="right", va="center")
    ax.text(2.08, -0.52, f"exact graph matches: greedy and lookahead {exact['greedy']}/{n} · random {exact['random']}/{n}", fontsize=9.9, color=MUTED, ha="right", va="center")
    ax.set_ylim(-0.82, 2.95)
    save(fig, "panel-4.png")
    return {
        "filename": "panel-4.png",
        "caption": f"Across the same {n} in-family pilot episodes, mean directed edge errors fall from {r_mean:g} edges for random to {g_mean:.4f} edges for greedy and lookahead, and exact graph matches rise from {exact['random']}/{n} to {exact['greedy']}/{n}; reversed arrows count twice.",
        "label": "fig:panel4",
        "alt": f"Point and error-bar chart of mean directed edge errors in edges across {n} in-family pilot episodes: Random {r_mean:g}, Greedy {g_mean:.4f}, Lookahead {l_mean:.4f}; exact matches {exact['random']}/{n} versus {exact['greedy']}/{n}; whiskers span 1.96 standard errors; lower is better.",
        "heading": "Greedy and lookahead reduce directed edge errors",
    }


# ---------------------------------------------------------------------------
# In-text figures (panels 5-7, paired, design, sensitivity)
# ---------------------------------------------------------------------------


def panel5() -> tuple[str, str]:
    rob = load("evidence/robustness.json")
    panel = rob["panel"]
    labels, vals = panel["labels"], panel["values"]
    cases = rob["cases"]
    total = len(cases[labels[0]]["histories"])
    zero_settings = sum(cases[label]["differing_history_count"] == 0 for label in labels)
    changed = [(label, v, cases[label]["differing_history_count"]) for label, v in zip(labels, vals) if v > 0]
    breaking = len(changed)
    max_gain = max(cases[label]["expected_lookahead_gain_nats"] for label in labels)

    def prior_text(label: str) -> str:
        fractions = [Fraction(x) for x in cases[label]["prior"]]
        if len(set(fractions)) == 1:
            return f"{fractions[0]} each"
        return "/".join(f"{float(x) * 100:g}" for x in fractions)

    fig = plt.figure(figsize=(11.5, 6.2), dpi=170, facecolor=PAPERWHITE)
    fig.text(0.045, 0.945, f"GNN  /  {SPEC['series'].upper()}", fontsize=10, color=ACCENT, weight="bold")
    fig.text(0.955, 0.945, "FOLLOW-UP  ·  PRIOR SENSITIVITY", fontsize=10, color=ACCENT, ha="right", weight="bold")
    fig.text(0.045, 0.885, panel["title"], fontsize=18.5, color=INK, weight="bold")
    fig.text(0.045, 0.835, f"Unit: {panel['unit']} · {total} passive histories per setting · zero means the first actions agree", fontsize=10.6, color=ACCENT)
    ax = fig.add_axes([0.29, 0.255, 0.65, 0.52])
    y = list(range(len(labels)))[::-1]
    ytick_labels = []
    for label in labels:
        ytick_labels.append(f"{label}\nprior {prior_text(label)} · {cases[label]['differing_history_count']}/{total}")
    for yi, v in zip(y, vals):
        color = ORANGE if v > 0 else MUTED
        ax.hlines(yi, 0, v, color=color, linewidth=3, alpha=0.9)
        ax.plot([v], [yi], marker="o", markersize=9, color=color, markerfacecolor=color if v > 0 else PAPERWHITE, markeredgewidth=1.8)
        ax.text(v + 1.2 if v > 0 else 1.4, yi, f"{v:.2f}%" if v > 0 else "0.00%", fontsize=11.3, color=INK, va="center", weight="bold" if v > 0 else "normal")
    ax.set_yticks(y, ytick_labels, fontsize=10.2)
    ax.set_xlim(-1.5, 58)
    ax.set_xticks([0, 20, 40], ["0", "20", "40"])
    ax.set_xlabel("percent of passive-history mass where greedy and lookahead first actions differ", fontsize=11.2, color=INK, labelpad=8)
    style_axes(ax)
    fig.text(0.045, 0.115, "TAKEAWAY", fontsize=10, color=ACCENT, weight="bold")
    fig.text(0.045, 0.072, f"Changing only prior weights breaks first-action agreement in {breaking} of {len(labels)} settings; the largest expected lookahead gain is {max_gain:.6f} nats.", fontsize=11.0, color=INK)
    fig.text(0.045, 0.032, f"Exploratory reweighting of the same three fixed mechanisms; {zero_settings} of {len(labels)} settings have 0 differing histories.", fontsize=9.2, color=MUTED)
    save(fig, "panel-5.png")
    changed_text = " and ".join(
        f"{v:.2f}% of passive-history mass ({count} of {total} histories) under the {label} prior"
        for label, v, count in changed
    )
    settings_alt = "; ".join(
        f"{label} ({prior_text(label)}) {v:.2f}% ({cases[label]['differing_history_count']}/{total})"
        for label, v in zip(labels, vals)
    )
    return (
        f"Changing only the prior weights breaks greedy and lookahead first-action agreement in {breaking} of {len(labels)} settings: {changed_text}; the largest expected lookahead gain is {max_gain:.6f} nats.",
        f"Horizontal lollipop chart of percent of passive-history mass where greedy and lookahead first actions differ across five priors, with prior weights and differing-history counts beside each row: {settings_alt}; {total} passive histories per setting.",
    )


def panel6() -> tuple[str, str]:
    ext = load("evidence/extension.json")
    plot = ext["plot"]
    labels, vals = plot["labels"], plot["values"]
    risks = {row["readout"]: row["risks"]["known_rate"] for row in ext["best"]}
    display = ["X", "XY", "XYZ", "XY + a", "XYZ + a"]
    fig = plt.figure(figsize=(11.5, 6.2), dpi=170, facecolor=PAPERWHITE)
    fig.text(0.045, 0.945, f"GNN  /  {SPEC['series'].upper()}", fontsize=10, color=ACCENT, weight="bold")
    fig.text(0.955, 0.945, "CONTRAST  ·  FIXED SCHEDULE", fontsize=10, color=ACCENT, ha="right", weight="bold")
    fig.text(0.045, 0.885, plot["title"], fontsize=18.0, color=INK, weight="bold")
    fig.text(0.045, 0.835, f"Unit: {plot['unit']} · exact rational risk for equally weighted chain–fork pair · hidden shared success probability", fontsize=10.3, color=ACCENT)
    ax = fig.add_axes([0.16, 0.265, 0.78, 0.50])
    y = list(range(len(labels)))[::-1]
    colors = [ACCENT if "a" in label else TEAL for label in labels]
    for yi, label, disp, v, color in zip(y, labels, display, vals, colors):
        ax.barh(yi, v, height=0.52, color=color, alpha=0.90)
        ax.text(v + 0.5, yi, f"{v:.3f}% ({risks[label]})", fontsize=11.0, color=INK, va="center", weight="bold")
    ax.set_yticks(y, display, fontsize=12.5)
    ax.set_xlim(0, 52)
    ax.set_xticks([0, 10, 20, 30, 40], ["0", "10", "20", "30", "40"])
    ax.set_xlabel("exact Bayes error (%) · lower is better", fontsize=11.2, color=INK, labelpad=8)
    style_axes(ax)
    ax.annotate("adding Z leaves error unchanged", xy=(37.5, y[1]), xytext=(35.5, (y[1] + y[2]) / 2), fontsize=9.1, color=MUTED, va="center")
    fig.text(0.045, 0.130, "TAKEAWAY", fontsize=10, color=ACCENT, weight="bold")
    fig.text(0.045, 0.088, "The assigned-node readout and a recorded success bit both lower exact two-trial error;", fontsize=11.0, color=INK)
    fig.text(0.045, 0.054, "+a is best at 34.912%, and adding Z never changes the risk.", fontsize=11.0, color=INK)
    fig.text(0.045, 0.022, "Exact two-trial risk from evidence/extension.json; +a denotes a recorded success indicator. Lower is better.", fontsize=9.0, color=MUTED)
    save(fig, "panel-6.png")
    return (
        f"Exact two-trial Bayes error with an unknown intervention success probability shared within each pair is {vals[0]:.3f}% with X alone, {vals[1]:.3f}% with XY or XYZ, and {vals[3]:.3f}% with a recorded success bit (+a); adding Z does not change the exact risk.",
        f"Horizontal bar chart of exact two-trial Bayes error in percent: X {vals[0]:.3f} ({risks['X']}), XY {vals[1]:.3f} ({risks['XY']}), XYZ {vals[2]:.3f} ({risks['XYZ']}), XY+a {vals[3]:.3f} ({risks['XY+a']}), XYZ+a {vals[4]:.3f} ({risks['XYZ+a']}); exact equally weighted chain-fork pair; lower is better.",
    )


def panel7() -> tuple[str, str]:
    gen = load("evidence/generative.json")
    held = gen["phases"]["heldout"]
    trials = [json.loads(line) for line in (ROOT / "evidence/trials.jsonl").read_text().splitlines() if line.strip()]
    held_trials = [row for row in trials if row.get("phase") == "heldout"]

    def usage(policy: str) -> tuple[float, int]:
        spent = statistics.fmean(row["public"][policy]["spent"] for row in held_trials)
        audits = sum(
            sum(1 for step in row["public"][policy]["trials"] if step.get("action", "").startswith("audit"))
            for row in held_trials
        )
        return spent, audits

    greedy_spent, greedy_audits = usage("greedy")
    adaptive_spent, adaptive_audits = usage("adaptive")
    order = ["greedy", "adaptive_masked", "adaptive", "random"]
    display = {"greedy": "Greedy", "adaptive_masked": "Adaptive masked", "adaptive": "Adaptive", "random": "Random"}
    labels = [display[p] for p in order]
    means = [held["scores"][p]["mean"] for p in order]
    ses = [held["scores"][p]["se"] for p in order]
    contrast = held["contrast"]
    fig = plt.figure(figsize=(11.5, 6.2), dpi=170, facecolor=PAPERWHITE)
    fig.text(0.045, 0.945, f"GNN  /  {SPEC['series'].upper()}", fontsize=10, color=ACCENT, weight="bold")
    fig.text(0.955, 0.945, "HELD OUT  ·  ADAPTIVE CAMPAIGN", fontsize=10, color=ACCENT, ha="right", weight="bold")
    fig.text(0.045, 0.885, "Held-out campaign performance", fontsize=18.5, color=INK, weight="bold")
    fig.text(0.045, 0.835, f"Unit: {gen['spec']['unit']} · lower is better · n = {held['n']} held-out campaigns · whiskers span 1.96 SE", fontsize=10.4, color=ACCENT)
    ax = fig.add_axes([0.23, 0.27, 0.70, 0.49])
    y = list(range(len(order)))[::-1]
    colors = [ACCENT, ORANGE, ORANGE, MUTED]
    markers = ["s", "D", "o", "o"]
    for yi, label, mean, se, color, marker in zip(y, labels, means, ses, colors, markers):
        ax.errorbar([mean], [yi], xerr=[1.96 * se], fmt=marker, color=color, ecolor=color, elinewidth=2.2, capsize=4.2, markersize=9.5)
        ax.text(mean, yi + 0.28, f"{fmtg(mean, 5)} ± {fmt(1.96 * se, 4)}", fontsize=10.8, color=INK, va="center", ha="center", weight="bold")
    ax.set_yticks(y, labels, fontsize=12.2)
    ax.set_xlim(0.50, 0.72)
    ax.set_xticks([0.50, 0.55, 0.60, 0.65, 0.70], ["0.50", "0.55", "0.60", "0.65", "0.70"])
    ax.set_xlabel("mean graph decision loss plus query cost per campaign", fontsize=11.2, color=INK, labelpad=8)
    style_axes(ax)
    ax.text(0.718, 3.72, f"paired adaptive − greedy = {fmt(contrast['mean'], 5)} (SE {fmt(contrast['se'], 5)})", fontsize=10.2, color=ORANGE, ha="right", va="center")
    ax.text(0.718, -0.60, "favorable / adverse / ties: 49 / 32 / 47 · x-axis starts at 0.50", fontsize=9.4, color=MUTED, ha="right", va="center")
    ax.set_ylim(-0.9, 3.95)
    fig.text(0.045, 0.130, "TAKEAWAY", fontsize=10, color=ACCENT, weight="bold")
    fig.text(0.045, 0.088, "Greedy has the lowest mean held-out loss, but the paired adaptive-minus-greedy difference", fontsize=11.0, color=INK)
    fig.text(0.045, 0.054, "is imprecise and compatible with no difference.", fontsize=11.0, color=INK)
    fig.text(
        0.045,
        0.022,
        f"Exact design gains do not establish realized campaign gains: greedy spent {round(greedy_spent, 2):.1f} credits with {greedy_audits} audits, adaptive {round(adaptive_spent, 2):.2f} credits with {adaptive_audits} audits.",
        fontsize=9.0,
        color=MUTED,
    )
    save(fig, "panel-7.png")
    return (
        f"Across {held['n']} held-out campaigns, mean graph decision loss plus query cost per campaign is {means[0]:.5f} for greedy, {means[1]:.5f} for adaptive masked, {means[2]:.5f} for adaptive and {means[3]:.5f} for random; the paired adaptive-minus-greedy difference is {contrast['mean']:.5f} (SE {contrast['se']:.5f}).",
        f"Point and error-bar chart of mean graph decision loss plus query cost per campaign across {held['n']} held-out campaigns: Greedy {means[0]:.5f}, Adaptive masked {means[1]:.5f}, Adaptive {means[2]:.5f}, Random {means[3]:.5f}; whiskers span 1.96 standard errors; paired adaptive-minus-greedy difference {contrast['mean']:.5f} (SE {contrast['se']:.5f}); lower is better.",
    )


def paired() -> tuple[str, str]:
    summaries = {
        "primary": (load("evidence/primary.json"), load("evidence/validation-summary.json")["primary"], load("evidence/public-summary.json")["studies"]["primary"]),
        "second": (load("evidence/second.json"), load("evidence/validation-summary.json")["second"], load("evidence/public-summary.json")["studies"]["second"]),
    }
    titles = {
        "primary": "A   Study I: graph misclassification loss per campaign · positive favors audit-conditioned",
        "second": "B   Study II: squared effect error per sample · positive favors assignment instrument",
    }
    specs = {k: load(f"studies/{k}/design.json") for k in ("primary", "second")}
    fig = plt.figure(figsize=(11.5, 7.2), dpi=170, facecolor=PAPERWHITE)
    fig.text(0.045, 0.955, f"GNN  /  {SPEC['series'].upper()}", fontsize=10, color=ACCENT, weight="bold")
    fig.text(0.955, 0.955, "EVIDENCE STAGES  ·  PAIRED GAINS", fontsize=10, color=ACCENT, ha="right", weight="bold")
    fig.text(0.045, 0.905, "Paired gains across original, validation and replication samples", fontsize=18.5, color=INK, weight="bold")
    fig.text(0.045, 0.862, "Points are oriented paired mean gains; whiskers span 1.96 paired standard errors; units differ between panels.", fontsize=10.5, color=MUTED)
    axes = [fig.add_axes([0.26, 0.565, 0.66, 0.245]), fig.add_axes([0.26, 0.13, 0.66, 0.245])]
    for ax, key, color in zip(axes, ("primary", "second"), (ACCENT, TEAL)):
        original, validation, replication = summaries[key]
        direction = -1 if specs[key]["direction"] == "min" else 1
        rows = []
        for phase in ("mechanism", "stress"):
            s = original["phases"][phase]["summary"]
            rows.append((phase, "Original", direction * s["delta"], s["se"], s["n"], "s", False))
            g, se = validation["phases"][phase]["gain"]
            rows.append((phase, "Validation", g, se, validation["phases"][phase]["n"], "D", False))
            g, se = replication["phases"][phase]["gain"]
            rows.append((phase, "Replication", g, se, replication["phases"][phase]["n"], "o", True))
        g, se = replication["phases"]["restored"]["gain"]
        rows.append(("restored", "Replication", g, se, replication["phases"]["restored"]["n"], "^", True))
        ylabels = []
        y = list(range(len(rows)))[::-1]
        minv = min(v - 1.96 * se for _, _, v, se, _, _, _ in rows)
        maxv = max(v + 1.96 * se for _, _, v, se, _, _, _ in rows)
        span = max(maxv - minv, 1e-6)
        ax.axvline(0, color=MUTED, linewidth=1.1)
        for yi, (phase, stage, value, se, n, marker, filled) in zip(y, rows):
            ax.errorbar(
                [value],
                [yi],
                xerr=[1.96 * se],
                fmt=marker,
                color=color,
                ecolor=color,
                markerfacecolor=color if filled else PAPERWHITE,
                markeredgecolor=color,
                markeredgewidth=1.8,
                elinewidth=2,
                capsize=4,
                markersize=8,
            )
            ax.text(
                max(0.0, value + 1.96 * se) + 0.035 * span,
                yi,
                fmt(value, 4, sign=True),
                fontsize=10.2,
                color=INK,
                va="center",
                weight="bold",
            )
            ylabels.append(f"{phase.capitalize()} · {stage.lower()} (n={n})")
        ax.set_yticks(y, ylabels, fontsize=9.8)
        ax.set_xlim(minv - 0.10 * span, maxv + 0.34 * span)
        ax.set_ylim(-0.7, len(rows) - 0.3)
        ax.set_title(titles[key], loc="left", fontsize=11.2, color=INK, weight="bold", pad=8)
        ax.set_xlabel("oriented paired gain (positive favors proposed policy)", fontsize=9.8, color=MUTED, labelpad=5)
        ax.tick_params(axis="both", labelsize=9.5, length=0, colors=INK)
        style_axes(ax)
        if key == "primary":
            ax.axhline(3.5, color=RULE, linewidth=0.8)
        else:
            ax.axhline(3.5, color=RULE, linewidth=0.8)
    n_orig = summaries["primary"][0]["phases"]["mechanism"]["summary"]["n"]
    n_val = summaries["primary"][1]["phases"]["mechanism"]["n"]
    n_rep = summaries["primary"][2]["phases"]["mechanism"]["n"]
    legend_handles = [
        Line2D([0], [0], marker="s", color=MUTED, mfc=PAPERWHITE, lw=0, markersize=8, markeredgewidth=1.8, label=f"Original ({n_orig})"),
        Line2D([0], [0], marker="D", color=MUTED, mfc=PAPERWHITE, lw=0, markersize=8, markeredgewidth=1.8, label=f"Validation ({n_val})"),
        Line2D([0], [0], marker="o", color=MUTED, lw=0, markersize=8, label=f"Replication ({n_rep})"),
        Line2D([0], [0], marker="^", color=MUTED, lw=0, markersize=8, label=f"Replication restored ({n_rep})"),
    ]
    fig.legend(handles=legend_handles, loc="lower center", ncol=4, frameon=False, fontsize=9.4, bbox_to_anchor=(0.5, 0.018), handletextpad=0.4, columnspacing=1.4)
    save(fig, "paired.png")
    return (
        f"Paired gains across evidence stages for both linked studies. Squares show the original {n_orig}-world samples, diamonds the independent {n_val}-world validation, circles the {n_rep}-world prospective replication and triangles its restoration diagnostic; whiskers span 1.96 paired standard errors and units differ by study.",
        "Two-panel forest plot of oriented paired gains with 1.96 paired standard-error whiskers. Study I (graph misclassification loss per campaign) shows original, validation and replication estimates for mechanism and stress plus replication restored; Study II (squared effect error per sample) shows the same stages; positive values favor the proposed policy.",
    )


def design_figure() -> tuple[str, str]:
    d1 = load("studies/primary/design.json")
    d2 = load("studies/second/design.json")
    p1, s1 = d1["parameters"], d1["settings"]
    p2, s2 = d2["parameters"], d2["settings"]
    gen = load("evidence/generative.json")
    spec = gen["spec"]
    par = spec["parameters"]
    n_dev = load("evidence/primary.json")["phases"]["development"]["summary"]["n"]
    n_mech = load("evidence/primary.json")["phases"]["mechanism"]["summary"]["n"]
    n_stress = load("evidence/primary.json")["phases"]["stress"]["summary"]["n"]
    n_val = load("evidence/validation-summary.json")["primary"]["phases"]["mechanism"]["n"]
    n_rep = load("evidence/public-summary.json")["studies"]["primary"]["phases"]["mechanism"]["n"]
    n_held = gen["phases"]["heldout"]["n"]

    fig = plt.figure(figsize=(11.5, 7.0), dpi=170, facecolor=PAPERWHITE)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.plot([0.04, 0.96], [0.955, 0.955], color=ACCENT, lw=2.4)
    ax.text(0.04, 0.988, f"GNN  /  {SPEC['series'].upper()}", fontsize=10, color=ACCENT, weight="bold", va="top")
    ax.text(0.96, 0.988, "METHODS  ·  DESIGN AT A GLANCE", fontsize=10, color=ACCENT, ha="right", va="top", weight="bold")
    ax.text(0.04, 0.927, "Two linked paired studies and one adaptive campaign", fontsize=18.5, color=INK, weight="bold", va="top")

    def box(x, y, w, h, color, title, lines, max_lines):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.006,rounding_size=0.016", facecolor=PAPERWHITE, edgecolor=color, linewidth=1.4))
        ax.text(x + 0.012, y + h - 0.017, title, fontsize=9.9, color=color, weight="bold", va="top")
        wrapped_lines = []
        for line in lines:
            wrapped_lines.extend(wrapped(line, 76))
        if len(wrapped_lines) > max_lines:
            raise ValueError(f"Design box too tall: {title} {len(wrapped_lines)} > {max_lines}")
        for i, line in enumerate(wrapped_lines):
            ax.text(x + 0.012, y + h - 0.050 - i * 0.027, line, fontsize=8.15, color=INK, va="top")

    def arrow(x, y0, y1, color):
        ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="-|>", mutation_scale=11, color=color, linewidth=1.5, shrinkA=0, shrinkB=0))

    left_x, right_x, col_w = 0.04, 0.515, 0.445
    box(
        left_x,
        0.555,
        col_w,
        0.285,
        ACCENT,
        "STUDY I · Audit-conditioned causal discovery",
        [
            f"Chain vs fork (G = 1 is fork); γ = {p1['strength']:g}; {p1['trials']} trials per campaign",
            "Completion C ~ Bernoulli(compliance); audit A agrees with probability accuracy; public sees (X, A)",
            f"Hidden: graph G, completion C, structural strength γ; planning c = {p1['model_compliance']:g}, a = {p1['model_accuracy']:g}",
            f"Development c = {s1['development'].get('compliance', p1['compliance']):g}, a = {s1['development'].get('accuracy', p1['accuracy']):g}; mechanism c = {s1['mechanism']['compliance']:g}, a = {s1['mechanism']['accuracy']:g}; stress c = {s1['stress']['compliance']:g}, a = {s1['stress']['accuracy']:g}",
            "Policies: marginal_readout pools readout; audit_conditioned conditions on A",
        ],
        8,
    )
    arrow(left_x + col_w / 2, 0.555, 0.530, ACCENT)
    box(
        left_x,
        0.338,
        col_w,
        0.185,
        ACCENT,
        "Decision and evaluation endpoints",
        [
            "Decision: choose fork when posterior P(G = 1) ≥ 1/2",
            "Score: graph misclassification loss per campaign (lower is better)",
            "Recovery: Brier loss for fork posterior, (G − p̂)²",
            "Paired unit: one seed and hidden graph; world labels shared",
        ],
        5,
    )
    arrow(left_x + col_w / 2, 0.338, 0.315, ACCENT)
    box(
        left_x,
        0.082,
        col_w,
        0.215,
        ACCENT,
        "Evidence stages (both studies)",
        [
            f"Development n = {n_dev}; mechanism n = {n_mech}; stress n = {n_stress}",
            f"Independent validation n = {n_val} fresh paired worlds per setting",
            f"Prospective replication n = {n_rep} fresh public labels per setting",
            "Restoration changes one factor of the stress model; same labels",
        ],
        7,
    )

    box(
        right_x,
        0.555,
        col_w,
        0.285,
        TEAL,
        "STUDY II · Encouragement under latent confounding",
        [
            f"Balanced Z, hidden U, receipt D, outcome Y; {p2['per_arm']} observations per arm",
            f"Effect τ = ±{p2['magnitude']:g}; first stage = {p2['first_stage']:g}; treatment confounding = {p2['treatment_confounding']:g}; outcome confounding = {s2['development'].get('outcome_confounding', p2['outcome_confounding']):g}",
            f"Planning cutoff = {p2['min_first_stage']:g}",
            f"Mechanism outcome confounding = {s2['mechanism']['outcome_confounding']:g}; stress first stage = {s2['stress']['first_stage']:g}, treatment confounding = {s2['stress']['treatment_confounding']:g}, outcome confounding = {s2['stress']['outcome_confounding']:g}",
            "Public: assignment Z, receipt D, outcome Y; hidden: liability U and effect τ",
        ],
        8,
    )
    arrow(right_x + col_w / 2, 0.555, 0.530, TEAL)
    box(
        right_x,
        0.338,
        col_w,
        0.185,
        TEAL,
        "Decision and evaluation endpoints",
        [
            "Comparator as_treated: outcome mean difference by receipt D",
            f"Proposal assignment_instrument: Wald ratio with guard {p2['min_first_stage']:.2f} and clip [-1, 1]",
            "Score: squared effect error per sample; recovery: absolute error",
            "Zero fallback below cutoff; complete guarded rule evaluated",
        ],
        5,
    )
    arrow(right_x + col_w / 2, 0.338, 0.315, TEAL)
    box(
        right_x,
        0.082,
        col_w,
        0.215,
        TEAL,
        "Evidence stages and adaptive campaign",
        [
            f"Same paired stages: development {n_dev}, mechanism {n_mech}, stress {n_stress}; validation and replication {n_val}",
            f"Adaptive campaign, separate from the paired studies: budget {par['budget']} credits; observe/intervene/audit costs {par['observe_cost']}/{par['intervene_cost']}/{par['audit_cost']}; loss fee {par['credit_fee']:g} per credit",
            f"Policies random, greedy, adaptive_masked, adaptive; development {n_dev}, held-out {n_held} campaigns; audit accuracy {par['audit_accuracy']:g}",
        ],
        7,
    )

    ax.add_patch(FancyBboxPatch((0.04, 0.008), 0.92, 0.052, boxstyle="round,pad=0.005,rounding_size=0.012", facecolor=PAPERWHITE, edgecolor=RULE, linewidth=1.0))
    ax.text(0.052, 0.034, "All values are read from studies/*/design.json, evidence/*.json and the campaign specification; synthetic worlds only.", fontsize=8.5, color=MUTED, va="center")
    save(fig, "design-flow.png")
    return (
        "Design at a glance for the two linked paired studies: observation channels, policy rules, information boundaries and evidence stages, together with the separate adaptive campaign specification.",
        f"Two-column schematic of Study I and Study II: Study I uses {p1['trials']} trials with hidden graph and completion and compares marginal readout with audit-conditioned graph prediction scored by misclassification loss and Brier recovery; Study II uses {p2['per_arm']} observations per arm with hidden liability and compares as-treated association with a first-stage-guarded Wald ratio scored by squared effect error and absolute error; both stages use {n_dev} development, {n_mech} mechanism, {n_stress} stress, {n_val} validation and {n_rep} replication worlds, with a separate adaptive campaign using a {par['budget']}-credit budget and costs {par['observe_cost']}, {par['intervene_cost']}, {par['audit_cost']} credits.",
    )


def sensitivity() -> tuple[str, str]:
    p = load("exploratory/primary.json")
    s = load("exploratory/second.json")
    fig = plt.figure(figsize=(11.5, 6.9), dpi=170, facecolor=PAPERWHITE)
    fig.text(0.045, 0.955, f"GNN  /  {SPEC['series'].upper()}", fontsize=10, color=ACCENT, weight="bold")
    fig.text(0.955, 0.955, "EXPLORATORY  ·  TWO-FACTOR SENSITIVITY", fontsize=10, color=ACCENT, ha="right", weight="bold")
    fig.text(0.045, 0.905, "Where the paired advantage changes sign", fontsize=18.5, color=INK, weight="bold")
    fig.text(0.045, 0.862, "Paired mean gains over 512 shared labels per point; whiskers span 1.96 paired standard errors; vertical lines mark zero.", fontsize=10.2, color=MUTED)
    panels = [
        (0.09, p, "Study I · audit accuracy", "model compliance", "audit accuracy", ACCENT, "lower left"),
        (0.57, s, "Study II · outcome confounding", "first stage", "outcome confounding", TEAL, "lower right"),
    ]
    for x0, data, title, nuisance_label, factor_label, color, legend_loc in panels:
        ax = fig.add_axes([x0, 0.27, 0.35, 0.51])
        levels = data["levels"]
        contexts = data["contexts"]
        cells = data["cells"]
        y_values = list(range(len(levels)))
        ax.axvline(0, color=MUTED, linewidth=1.1)
        context_styles = [
            {"color": color, "marker": "o", "linestyle": "-", "mfc": color},
            {"color": ORANGE, "marker": "s", "linestyle": "--", "mfc": PAPERWHITE},
        ]
        for ci, context in enumerate(contexts):
            curve = [c for c in cells if c["context"] == context]
            assert [c["value"] for c in curve] == levels
            offset = -0.14 if ci == 0 else 0.14
            gains = [c["gain"][0] for c in curve]
            ses = [c["gain"][1] for c in curve]
            ax.errorbar(
                gains,
                [i + offset for i in y_values],
                xerr=[1.96 * se for se in ses],
                fmt=context_styles[ci]["marker"],
                color=context_styles[ci]["color"],
                ecolor=context_styles[ci]["color"],
                markerfacecolor=context_styles[ci]["mfc"],
                markeredgewidth=1.6,
                elinewidth=1.8,
                capsize=3.2,
                markersize=6.8,
                linestyle="none",
                label=f"{nuisance_label} = {context:g}",
            )
            ax.plot(gains, [i + offset for i in y_values], color=context_styles[ci]["color"], linestyle=context_styles[ci]["linestyle"], linewidth=1.1, alpha=0.7)
        ax.set_yticks(y_values, [f"{v:g}" for v in levels])
        ax.invert_yaxis()
        ax.set_ylabel(factor_label, fontsize=10.2, color=INK, labelpad=6)
        ax.set_xlabel("← favors comparator   ·   paired gain   ·   favors proposal →", fontsize=9.0, color=MUTED, labelpad=6)
        ax.set_title(title, loc="left", fontsize=11.2, color=INK, weight="bold", pad=8)
        ax.text(
            0.5,
            -0.32,
            f"interaction {fmt(data['interaction'][0], 5, sign=True)} (SE {fmt(data['interaction'][1], 5)}) · n = {data['n']} labels per cell · exploratory",
            transform=ax.transAxes,
            ha="center",
            fontsize=8.2,
            color=MUTED,
        )
        ax.tick_params(axis="both", labelsize=9.2, length=0, colors=INK)
        style_axes(ax)
        ax.legend(loc=legend_loc, frameon=True, facecolor=PAPERWHITE, edgecolor=RULE, framealpha=0.95, fontsize=7.9, handletextpad=0.4, borderpad=0.5)
    save(fig, "sensitivity-forest.png")
    return (
        f"Two-factor exploratory sensitivity of the paired gains. Audit accuracy generally raises the Study I gain across the grid under both assumed-compliance settings, while outcome confounding raises the Study II gain under both first-stage settings (so reducing outcome confounding lowers it); points are paired mean gains over {p['n']} shared labels and whiskers span 1.96 paired standard errors.",
        f"Two-panel forest sensitivity plot: Study I gain in graph misclassification loss per campaign across audit accuracy levels {p['levels'][0]:g} to {p['levels'][-1]:g} for model compliance {p['contexts'][0]:g} and {p['contexts'][1]:g}, interaction {p['interaction'][0]:.5f} (SE {p['interaction'][1]:.5f}); Study II gain in squared effect error per sample across outcome confounding levels {s['levels'][0]:g} to {s['levels'][-1]} for first stage {s['contexts'][0]:g} and {s['contexts'][1]:g}, interaction {s['interaction'][0]:.5f} (SE {s['interaction'][1]:.5f}); zero lines included; {p['n']} paired labels per point.",
    )


# ---------------------------------------------------------------------------
# Registry, plates and manuscript figure-line synchronisation
# ---------------------------------------------------------------------------


def sync_figure_line(chapter: str, label: str, filename: str, caption: str, alt: str, width: str) -> None:
    path = PAPER / chapter
    text = path.read_text()
    pattern = re.compile(r"^!\[[^\n]*\]\(figures/" + re.escape(filename) + r"\)\{#" + re.escape(label) + r"[^\n]*\}$", re.M)
    replacement = f'![{caption}](figures/{filename}){{#{label} width={width} fig-alt="{alt}"}}'
    matches = pattern.findall(text)
    if len(matches) != 1:
        raise ValueError(f"Expected one image line for {label} in {chapter}, found {len(matches)}")
    updated = pattern.sub(lambda _: replacement, text, count=1)
    if updated != text:
        path.write_text(updated)


def main() -> None:
    FIG.mkdir(exist_ok=True, parents=True)
    (ROOT / "output/figures").mkdir(exist_ok=True, parents=True)
    record = load("publication.json")

    plates = [plate1(), plate2(), plate3(), plate4()]
    for i, entry in enumerate(plates, 1):
        md = f'# {entry["heading"]}\n\n![{entry["caption"]}](figures/{entry["filename"]}){{#{entry["label"]} width=100% fig-alt="{entry["alt"]}"}}\n'
        (PAPER / f"00{chr(i + 96)}_plate.md").write_text(md)

    p5_caption, p5_alt = panel5()
    p6_caption, p6_alt = panel6()
    p7_caption, p7_alt = panel7()
    design_caption, design_alt = design_figure()
    sensitivity_caption, sensitivity_alt = sensitivity()
    paired_caption, paired_alt = paired()
    cover(record)

    sync_figure_line("03_results.md", "fig:panel5", "panel-5.png", p5_caption, p5_alt, "94%")
    sync_figure_line("03_results.md", "fig:panel6", "panel-6.png", p6_caption, p6_alt, "94%")
    sync_figure_line("03_results.md", "fig:panel7", "panel-7.png", p7_caption, p7_alt, "94%")
    sync_figure_line("03_results.md", "fig:sensitivity", "sensitivity-forest.png", sensitivity_caption, sensitivity_alt, "94%")
    sync_figure_line("02_methods.md", "fig:design", "design-flow.png", design_caption, design_alt, "94%")
    sync_figure_line("04_discussion.md", "fig:paired", "paired.png", paired_caption, paired_alt, "94%")

    records = [
        {
            "filename": entry["filename"],
            "caption": entry["caption"],
            "label": entry["label"],
            "metadata": {"alt_text": entry["alt"]},
            "generated_by": "scripts/illustrate.py",
        }
        for entry in plates
    ]
    records.extend(
        [
            {"filename": "panel-5.png", "caption": p5_caption, "label": "fig:panel5", "metadata": {"alt_text": p5_alt}, "generated_by": "scripts/illustrate.py"},
            {"filename": "panel-6.png", "caption": p6_caption, "label": "fig:panel6", "metadata": {"alt_text": p6_alt}, "generated_by": "scripts/illustrate.py"},
            {"filename": "panel-7.png", "caption": p7_caption, "label": "fig:panel7", "metadata": {"alt_text": p7_alt}, "generated_by": "scripts/illustrate.py"},
            {"filename": "design-flow.png", "caption": design_caption, "label": "fig:design", "metadata": {"alt_text": design_alt}, "generated_by": "scripts/illustrate.py"},
            {"filename": "sensitivity-forest.png", "caption": sensitivity_caption, "label": "fig:sensitivity", "metadata": {"alt_text": sensitivity_alt}, "generated_by": "scripts/illustrate.py"},
            {"filename": "paired.png", "caption": paired_caption, "label": "fig:paired", "metadata": {"alt_text": paired_alt}, "generated_by": "scripts/illustrate.py"},
        ]
    )
    (FIG / "figure_registry.json").write_text(
        json.dumps(
            {"schema_version": "template-infrastructure-figure-registry-v1", "figures": records},
            indent=2,
            ensure_ascii=False,
        )
        + "\n"
    )
    for path in FIG.iterdir():
        if path.suffix in (".png", ".json"):
            shutil.copyfile(path, ROOT / "output/figures" / path.name)

    config_path = PAPER / "config.yaml"
    cfg = yaml.safe_load(config_path.read_text())
    cfg["paper"]["title"] = record["title"]
    cfg["paper"]["cover"]["image"] = "docs/manuscript/figures/cover.png"
    cfg["paper"]["cover"]["alt"] = record["alt"]
    cfg["paper"]["frontmatter"] = [f"00{chr(i + 96)}_plate.md" for i in range(1, 5)]
    cfg["publication"] = {"release_status": "published", "doi": record["doi"]}
    config_path.write_text(yaml.safe_dump(cfg, sort_keys=False, allow_unicode=True, width=1000))


if __name__ == "__main__":
    main()
