---
title: "The Research Record"
when: "Research record folder, knowledge confidence, validation, privacy"
tags: [ux-research, research-record, knowledge, confidence, privacy, config]
related: [product-design/working-with-the-product-team]
---

# The Research Record

Echo keeps what the team knows about its users in `{modules.product-design.record_folder}` (default `{project-root}/research/`, set by `bmad setup product-design`): study cards, pseudonymised session notes, and knowledge items `K-n` with a confidence (low, medium, high, established) and an origin (field, desk research, expert).

- Study documents land in `{output_folder}/{active_initiative}/`; the study card links them.
- Insights enter as drafts and become validated only when the user confirms them.
- Desk research alone caps at medium confidence, expert opinion at low.
- Knowledge unconfirmed for twelve months, or contradicted, is flagged for a recheck (`knowledge-review`).
- The record holds no names: participants are `#id`. Whether to commit it is the team's call.
