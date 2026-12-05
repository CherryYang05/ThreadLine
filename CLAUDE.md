# Claude Code Guide for ThreadLine

@AGENTS.md

## Quick Commands

- Validate all Markdown links, tables, JSON Schemas, Agent Skills, and Golden Fixtures before committing:
  ```bash
  python3 scripts/verify_repo.py
  ```
- Load `.agents/skills/spec-and-contract-check/SKILL.md` whenever editing specs, schemas, or implementing work packages (`WP-P0-*` through `WP-P2-*`).
