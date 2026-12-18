---
title: ""
template: research-synthesis
label: "Research Synthesis"
version: 1.0.0
category: understand
description: "Analysis of interviews or sessions: coded units, themes, contradictions, insights with ids and a verdict per hypothesis."
not_for: "The decision-maker summary and objections (`research-readout`); a persona or journey built from the insights (`evidence-persona`, `journey-map`); a usability test's results (`usability-test`)."
agents: [bmad-agent-ux-researcher]
facilitation_order: [sessions-analysed, coding, themes, contradictions, insights, hypotheses, open-questions, design-directions]
guidance: guidance-research.md
rubric: rubric-research-findings.md
status: draft
created: ""
updated: ""
---

<!-- purpose: Turn the study's session notes into insights the team can cite by id, each traced to what participants said and did, and settle each hypothesis. -->

<!-- stance: An analyst who cuts notes into single ideas before grouping, groups by what emerges rather than by the guide, then regroups from another angle (journey step, profile, frequency, intensity) and keeps the one that best serves the decision. A contradiction is a lead. A need is never inferred beyond what a verbatim supports. Count participants, never percentages. -->

<!-- opening: The study's sessions in `sessions/`, all read in full before anything is drafted (delegate long sets to subagents returning coded units). Say how many sessions, which profiles, and anything missing against the quota; analysis needs about three hours per hour of session, so name it when the user compresses that. -->

<!-- inputs: The study card, its research plan and hypotheses, every session note, desk research when any. Only the user knows which signals the moderators flagged that the notes do not carry. -->

<!-- writing:
  - Participants are `#id` linked to their session note.
  - Insights are descriptive, never prescriptive; recommendations live only in Design directions.
-->

<!-- done when: Every insight cites at least one verbatim or behaviour with its `#id` and a count, answers "so what?", and every hypothesis has a verdict with its evidence. -->

<!-- next: Distil the insights into the record as drafts and ask the user to validate them; then `research-readout`, and `evidence-persona` or `journey-map` when the team needs a model. Hand Sally and John the `INS-n` ids. -->

# {title}

## Sessions analysed
<!-- Sessions by `#id` and profile, date, out-of-profile participants and protocol changes, and what the sample cannot represent. -->

## Coding
<!-- The working table, one row per single idea: unit id `U-n`, `#id`, guide theme, unit, type (said, did, felt, need, workaround), source note. A unit belonging to two groups is duplicated and marked. Kept as an annex: put it last in the reader's order when the view is built. -->

## Themes
<!-- Emerging themes with a short name, their verbatims with `#id`, the pattern, "n of N" participants, emotional intensity, and the angle that revealed it. Workarounds are coded apart as design clues. -->

## Contradictions
<!-- Each: who said what (`#id`), where the gap comes from (profile, context, expertise, task, the way it was asked), an explanation to test, and how to settle it. -->

## Insights
<!-- At most five or six, as `INS-n` with a bold handle: descriptive statement, evidence (verbatim and behaviour, "n of N"), frequency (isolated, recurring, systematic), user and business impact, so what for the decision, hypothesis concerned or "new", and a "how might we" question. Mark the confidence each would carry in the record. Done when someone who never saw a session could defend each insight from its evidence. -->

## Hypotheses
<!-- Each `H-n`: confirmed, refuted or unsettled, with the `INS-n` and count behind it. Unsettled goes to Open questions, not to failure. -->

## Open questions
<!-- Profiles to recruit next, questions left unanswered, contradictions to resolve. -->

## Design directions
<!-- optional. Table: `INS-n`, priority, direction for a solution, success measure, next step (test, prototype, experiment), risk if ignored. Directions are leads for Sally and John, not designs. -->
