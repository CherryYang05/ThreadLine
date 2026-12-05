#!/usr/bin/env python3
"""Deterministic, zero-dependency repository & contract verifier for ThreadLine.

Checks:
1. Markdown relative links and table column consistency across the entire repo.
2. Agent Skills (SKILL.md) frontmatter structure and directory naming.
3. Domain JSON Schema internal $ref integrity and MCP tool contract completeness.
4. Golden Acceptance Fixture mathematical & state-machine invariants against canonical enums.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


def fail(msg: str) -> None:
    print(f"[FAIL] {msg}", file=sys.stderr)
    sys.exit(1)


def check_markdown_files() -> int:
    md_files = sorted(
        p for p in REPO_ROOT.rglob("*.md") if ".git" not in p.parts and "node_modules" not in p.parts
    )
    link_re = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        # 1. Relative file links
        for match in link_re.finditer(text):
            href = match.group(2).strip()
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel_path = href.split("#", 1)[0]
            target = (md.parent / rel_path).resolve()
            if not target.exists():
                fail(f"Broken relative link in {md.relative_to(REPO_ROOT)}: '{href}' -> {target}")

        # 2. Markdown table column consistency (ignoring fenced code blocks)
        in_fence = False
        in_table = False
        expected_cols: int | None = None
        for line_no, raw_line in enumerate(text.splitlines(), start=1):
            stripped = raw_line.strip()
            if stripped.startswith("```"):
                in_fence = not in_fence
                in_table = False
                expected_cols = None
                continue
            if in_fence:
                continue
            if stripped.startswith("|") and stripped.endswith("|"):
                cols = len(stripped.split("|")[1:-1])
                if not in_table:
                    in_table = True
                    expected_cols = cols
                elif cols != expected_cols:
                    fail(
                        f"Table column mismatch in {md.relative_to(REPO_ROOT)}:{line_no} "
                        f"(got {cols}, expected {expected_cols})"
                    )
            else:
                in_table = False
                expected_cols = None
    return len(md_files)


def check_skills() -> int:
    skill_files = sorted(
        list((REPO_ROOT / "skills").glob("*/SKILL.md"))
        + list((REPO_ROOT / ".agents" / "skills").glob("*/SKILL.md"))
    )
    if not skill_files:
        fail("No SKILL.md files found under skills/ or .agents/skills/.")
    fm_re = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
    for sf in skill_files:
        content = sf.read_text(encoding="utf-8")
        m = fm_re.match(content)
        if not m:
            fail(f"Missing YAML frontmatter in {sf.relative_to(REPO_ROOT)}")
        fm = m.group(1)
        name_m = re.search(r"^name:\s*(\S+)\s*$", fm, re.MULTILINE)
        desc_m = re.search(r"^description:\s*(.+)$", fm, re.MULTILINE)
        if not name_m or not desc_m:
            fail(f"SKILL.md frontmatter must include 'name' and 'description': {sf.relative_to(REPO_ROOT)}")
        if name_m.group(1) != sf.parent.name:
            fail(
                f"Skill name '{name_m.group(1)}' does not match folder '{sf.parent.name}' "
                f"in {sf.relative_to(REPO_ROOT)}"
            )
    return len(skill_files)


def check_schemas_and_fixtures() -> None:
    schema_path = REPO_ROOT / "specs" / "schemas" / "domain-entities.schema.json"
    mcp_path = REPO_ROOT / "specs" / "mcp" / "threadline-mcp-tools.json"
    fixture_path = REPO_ROOT / "specs" / "fixtures" / "rsi-hccl-golden.fixture.json"

    for p in (schema_path, mcp_path, fixture_path):
        if not p.exists():
            fail(f"Missing required spec file: {p.relative_to(REPO_ROOT)}")

    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    defs = schema.get("$defs", {})

    # Verify all internal $ref targets exist
    def walk_refs(node: object) -> None:
        if isinstance(node, dict):
            ref = node.get("$ref")
            if isinstance(ref, str) and ref.startswith("#/$defs/"):
                def_name = ref.split("#/$defs/", 1)[1]
                if def_name not in defs:
                    fail(f"Unresolved $ref '{ref}' in {schema_path.relative_to(REPO_ROOT)}")
            for v in node.values():
                walk_refs(v)
        elif isinstance(node, list):
            for item in node:
                walk_refs(item)

    walk_refs(schema)

    # Check MCP tools contract
    mcp = json.loads(mcp_path.read_text(encoding="utf-8"))
    expected_tools = {
        "get_continuation_brief",
        "commit_session_outcome",
        "query_learning_archive",
        "propose_or_commit_plan",
        "revise_archive_record",
        "get_or_save_weekly_report",
    }
    actual_tools = {t["name"] for t in mcp.get("tools", [])}
    if actual_tools != expected_tools:
        fail(f"MCP tool set mismatch: got {sorted(actual_tools)}, expected {sorted(expected_tools)}")

    # Check Golden Fixture invariants
    fixture = json.loads(fixture_path.read_text(encoding="utf-8"))
    bench = fixture["domain_benchmark"]
    standards = bench["standards"]
    total_weight = sum(s["weight"] for s in standards)
    plan_40_weight = sum(s["weight"] for s in standards if s.get("in_40pt_plan"))
    if total_weight != 100:
        fail(f"Benchmark weights must sum to 100, got {total_weight}")
    if plan_40_weight != 40:
        fail(f"Committed 40pt plan standards must sum to 40, got {plan_40_weight}")
    if len(bench["core_topics"]) != bench["core_topic_count"]:
        fail("core_topics length does not match core_topic_count")

    for step in fixture["rsi_benchmark_scenarios"]:
        for key in ("expected", "expected_when_overdue", "expected_after_formal_fail"):
            if key in step:
                exp = step[key]
                if {"V", "F", "U"} <= exp.keys() and exp["V"] + exp["F"] + exp["U"] != 100:
                    fail(f"V+F+U != 100 in {step['step_id']} ({key})")

    depths = set(defs["MasteryDepth"]["enum"])
    assists = set(defs["AssistanceLevel"]["enum"])
    cons_states = set(defs["ConsolidationState"]["enum"])
    gap_statuses = set(defs["GapStatus"]["enum"])
    entry_modes = set(defs["EntryMode"]["enum"])

    for sc in fixture["adaptive_feedback_scenarios"]:
        exp = sc["expected"]
        if "selected_entry_mode" in exp and exp["selected_entry_mode"] not in entry_modes:
            fail(f"Invalid entry_mode in {sc['step_id']}")
        for k, v in exp.items():
            if k.endswith("_consolidation_state") and v not in cons_states:
                fail(f"Invalid consolidation_state '{v}' in {sc['step_id']}")
            if k.endswith("_gap_status") and v not in gap_statuses:
                fail(f"Invalid gap_status '{v}' in {sc['step_id']}")
            if k.endswith("_effective_depth") and v not in depths:
                fail(f"Invalid depth '{v}' in {sc['step_id']}")

    # Verify critical domain gate assertions in golden fixture
    day2 = next(s for s in fixture["adaptive_feedback_scenarios"] if s["step_id"].startswith("hccl_day2"))
    scaffold_obs = next(d for d in day2["input"]["delayed_checks"] if d["assistance_level"] in assists and d["assistance_level"] == "scaffolded")
    if scaffold_obs["claimed_depth"] == "recall" and day2["expected"]["stream_notify_effective_depth"] != "recognition":
        fail("Invariant violation: scaffolded observation must be capped at 'recognition'")


def main() -> None:
    md_count = check_markdown_files()
    skill_count = check_skills()
    check_schemas_and_fixtures()
    print(
        f"[OK] Verified {md_count} Markdown files, {skill_count} Agent Skills, "
        f"Domain JSON Schema, 6 MCP tool contracts, and Golden Acceptance Fixtures."
    )


if __name__ == "__main__":
    main()
