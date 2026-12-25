# Prompt Guard for Codex / Claude Code

## Step 1 — Mode
Ask: "1) Sana sorayım  2) Ben karar vereyim"

## ASK
- Run: python scripts/analyze_gaps.py "<request>"
- Ask ≤ 6 questions with defaults.
- Write SPEC.md from templates/ask_spec.md. Confirm. Then code.

## AUTOPILOT
- Run analyzer (do NOT ask).
- Simulate flows. Extract principles (no copy).
- Write SPEC.md from templates/autopilot_spec.md. Code immediately.

## Hard Rules
- No code without SPEC.md.
- Every SPEC.md gets auto guardrails.
- Decisions include Gerekçe + Risk.
