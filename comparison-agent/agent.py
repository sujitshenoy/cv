#!/usr/bin/env python3
"""Comparison Framework Agent: designs (does not perform) a comparison of 2+ items."""
import argparse
import json
import sys
from pathlib import Path
from typing import List, Literal

import anthropic
from pydantic import BaseModel, Field

MODEL = "claude-opus-5-5"
SYSTEM = (Path(__file__).parent / "SYSTEM_PROMPT.md").read_text()


class Item(BaseModel):
    name: str
    description: str


class Audience(BaseModel):
    role: str
    priorities: List[str]


class Rubric(BaseModel):
    score_1: str
    score_3: str
    score_5: str


class Criterion(BaseModel):
    name: str
    definition: str
    why_it_matters: str
    measurement: str
    type: Literal["quantitative", "qualitative", "binary"]
    rubric: Rubric
    weight: float = Field(description="Percent of total; all criteria sum to 100")
    dealbreaker: bool
    data_sources: List[str]


class Dimension(BaseModel):
    name: str
    description: str
    criteria: List[Criterion]


class DimWeight(BaseModel):
    dimension: str
    weight: float


class Profile(BaseModel):
    name: str
    for_whom: str
    weights: List[DimWeight]


class Scope(BaseModel):
    assumptions: List[str]
    in_scope: List[str]
    out_of_scope: List[str]
    time_horizon: str


class Framework(BaseModel):
    title: str
    description: str
    items: List[Item]
    comparison_type: str
    comparability_notes: str
    decision_question: str
    audiences: List[Audience]
    scope: Scope
    dimensions: List[Dimension]
    weighting_profiles: List[Profile]
    scoring_method: List[str]
    data_collection_checklist: List[str]
    pitfalls: List[str]
    output_template_columns: List[str]


def build(items: List[str], ctx: str = "") -> Framework:
    c = anthropic.Anthropic()
    msg = "Design a comparison framework for: " + " vs ".join(items)
    if ctx:
        msg += f"\n\nContext: {ctx}"
    with c.beta.messages.stream(
        model=MODEL,
        max_tokens=64000,
        system=SYSTEM,
        thinking={"type": "adaptive"},
        output_config={"effort": "high"},
        output_format=Framework,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        messages=[{"role": "user", "content": msg}],
    ) as s:
        r = s.get_final_message()
    if r.stop_reason == "refusal":
        raise RuntimeError("Request was declined by the model.")
    if r.stop_reason == "max_tokens":
        raise RuntimeError("Output truncated; try fewer items or narrower context.")
    return r.parsed_output


def check(f: Framework) -> List[str]:
    w = []
    t = sum(cr.weight for d in f.dimensions for cr in d.criteria)
    if abs(t - 100) > 0.5:
        w.append(f"Criterion weights sum to {t:g}, not 100.")
    names = {d.name for d in f.dimensions}
    for p in f.weighting_profiles:
        pt = sum(x.weight for x in p.weights)
        if abs(pt - 100) > 0.5:
            w.append(f"Profile '{p.name}' sums to {pt:g}, not 100.")
        miss = names - {x.dimension for x in p.weights}
        if miss:
            w.append(f"Profile '{p.name}' missing: {', '.join(sorted(miss))}.")
    return w


def bullets(xs):
    return "\n".join(f"- {x}" for x in xs)


def to_md(f: Framework) -> str:
    o = [f"# {f.title}", "", f.description, ""]
    o += ["## Items", "", "| Item | What it is |", "|---|---|"]
    o += [f"| {i.name} | {i.description} |" for i in f.items]
    o += ["", "## Comparison type", "", f.comparison_type, "", f.comparability_notes, ""]
    o += ["## Decision question", "", f"> {f.decision_question}", ""]
    o += ["## Audiences", ""]
    o += [f"- **{a.role}**: {'; '.join(a.priorities)}" for a in f.audiences]
    s = f.scope
    o += ["", "## Scope", "", f"**Time horizon:** {s.time_horizon}", "",
          "**Assumptions**", bullets(s.assumptions), "",
          "**In scope**", bullets(s.in_scope), "",
          "**Out of scope**", bullets(s.out_of_scope), ""]
    o += ["## Dimensions & criteria", ""]
    for d in f.dimensions:
        dw = sum(c.weight for c in d.criteria)
        o += [f"### {d.name} ({dw:g}%)", "", d.description, ""]
        for c in d.criteria:
            gate = " · **Deal-breaker**" if c.dealbreaker else ""
            o += [f"#### {c.name} ({c.weight:g}%, {c.type}{gate})", "",
                  f"- **Definition:** {c.definition}",
                  f"- **Why it matters:** {c.why_it_matters}",
                  f"- **How to measure:** {c.measurement}",
                  f"- **Sources:** {', '.join(c.data_sources)}",
                  f"- **Rubric:** 1 = {c.rubric.score_1} · 3 = {c.rubric.score_3} · 5 = {c.rubric.score_5}", ""]
    dims = [d.name for d in f.dimensions]
    o += ["## Weighting profiles", "", "| Profile | For | " + " | ".join(dims) + " |",
          "|---|---|" + "---|" * len(dims)]
    for p in f.weighting_profiles:
        m = {x.dimension: x.weight for x in p.weights}
        o.append(f"| {p.name} | {p.for_whom} | " + " | ".join(f"{m.get(n, 0):g}" for n in dims) + " |")
    o += ["", "## Scoring method", ""] + [f"{i}. {x}" for i, x in enumerate(f.scoring_method, 1)]
    o += ["", "## Data collection checklist", ""] + [f"- [ ] {x}" for x in f.data_collection_checklist]
    o += ["", "## Pitfalls & biases", "", bullets(f.pitfalls), ""]
    cols = f.output_template_columns
    o += ["## Output template", "", "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols), ""]
    return "\n".join(o)


def main():
    ap = argparse.ArgumentParser(description="Design a comparison framework (no verdict).")
    ap.add_argument("items", nargs="+", help="Two or more things to compare")
    ap.add_argument("-c", "--context", default="", help="Industry, audience, budget, region…")
    ap.add_argument("-f", "--format", choices=["md", "json"], default="md")
    ap.add_argument("-o", "--out", help="Write to file instead of stdout")
    a = ap.parse_args()
    if len(a.items) < 2:
        ap.error("Provide at least two items.")
    try:
        f = build(a.items, a.context)
    except RuntimeError as e:
        sys.exit(str(e))
    for w in check(f):
        print(f"warning: {w}", file=sys.stderr)
    txt = f.model_dump_json(indent=2) if a.format == "json" else to_md(f)
    if a.out:
        Path(a.out).write_text(txt)
        print(f"Saved {a.out}", file=sys.stderr)
    else:
        print(txt)


if __name__ == "__main__":
    main()
