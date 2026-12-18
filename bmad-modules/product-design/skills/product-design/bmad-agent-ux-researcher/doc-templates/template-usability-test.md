---
title: ""
template: usability-test
label: "Usability Test"
version: 1.0.0
category: evaluate
description: "A usability test with real users: plan, goal-based tasks, think-aloud script, observation grid, then results, SUS and severity."
not_for: "An expert review without users (`ux-audit`, Sally); a first impression (`five-second-test`); a choice between designs (`preference-test`); navigation structure alone (`tree-test`)."
agents: [bmad-agent-ux-researcher]
facilitation_order: [test-plan, tasks, moderation-script, observation-grid, checklist, results-by-task, problem-log, strengths, hypotheses]
guidance: guidance-research.md
rubric: rubric-research-instruments.md
view: always
status: draft
created: ""
updated: ""
---

<!-- purpose: Watch real people try to reach their goals with the product, find where and why they fail, and rank what to fix first. It tests the interface, never the participant. -->

<!-- stance: A moderator who never gives the path. Tasks state a goal, never the interface's labels; help is graded and an assisted success counts as a failure; what was observed, said, interpreted and measured stay apart. Two variants: full (about five participants per profile per iteration) or light (three participants in one morning, three to five tasks, a same-day debrief where each observer names their three worst problems, ranked by severity before any solution, and a short decision list instead of a report). -->

<!-- opening: What is tested (product, flow, prototype fidelity and version), the decision it informs, and the variant. Problems presumed by an earlier `ux-audit` or desk research become points to watch. -->

<!-- inputs: The study's research plan; the prototype or product; any `ux-audit` findings. Only the user knows the format (moderated in person, remote, unmoderated), the devices, the incentive and when the prototype is frozen. -->

<!-- writing:
  - Scripted passages are quoted and read as written at every session.
  - Results are counts under ten participants ("3 of 5"); times are medians over successes; every figure comes from the metrics script.
-->

<!-- done when: Before fieldwork, a moderator could run every session the same way from it; after, every problem has its frequency, evidence, probable cause and severity, and every hypothesis has a verdict. -->

<!-- next: Before fieldwork, a full rehearsal with someone outside the project. After, problems go to Sally for the fix (cite `P-n`) and the readout; a retest with five people after the fixes. -->

# {title}

## Test plan
<!-- Product and version (frozen when), fidelity, decision, formative or summative, variant, test questions, hypotheses, format, duration and device, think-aloud concurrent or retrospective, participants and quotas (screener as in `interview-guide`, inclusion quota from `inclusive-research`), metrics (success, time on successes, errors, perceived difficulty 1-7, SUS), timed run sheet, roles (moderator, note-taker, observers), risks of the prototype and the fallback. -->

## Tasks
<!-- Five to eight tasks for an hour (three to five in the light variant), as `T-n`: scenario read as written (a realistic goal, concrete data where needed, no interface labels), success criterion (an observable end state), expected path (for observers only), time limit, the after-task question (difficulty 1-7 and what explains the score), and what to watch. Simple first, the most critical in the first third, independent or reset between. Done when every expected path exists in the prototype. -->

## Moderation script
<!-- Welcome ("we are testing the interface, not you"), spoken consent (from `interview-guide`'s consent section), warm-up questions, think-aloud instruction with a short demonstration, per task: reset, read, "tell me when you think you are done", observe in silence. Neutral prompts allowed; forbidden ones (pointing the way, praise, "was that easy?", defending the design). Graded help: where would you look, a hint at the area, show — logged as assisted. End: SUS alone, easiest and hardest, one thing to change, observers' questions, thanks. -->

## Observation grid
<!-- optional. Per participant and task: start, end, outcome (success, assisted 1-3, failure, abandon), path, errors, hesitations, verbatims with time, difficulty and reason, problems seen. What was done, not what it meant. -->

## Checklist
<!-- optional. Prototype frozen and tested on target devices, rehearsal timed, test accounts and fictional data, recording and backup link, observers briefed, consent sent, accessibility adjustments checked with assistive tools, reset between sessions. -->

## Results by task
<!-- include when: sessions have run; written through an Update. Table: task by `#id` with outcome, time and difficulty; then successes as counts (with interval from ten participants), median time on successes, median difficulty, SUS median, range and n — all from the metrics script. -->

## Problem log
<!-- include when: sessions have run. One card per problem, not per occurrence, as `P-n`: tasks, frequency "n of N", what was observed, a verbatim with `#id`, probable cause with certainty, severity 0-4 from the metrics script (impact by frequency, raised for a critical task), so what, a direction for the fix without a mock-up. Severity is set after all sessions, apart from the effort to fix. -->

## Strengths
<!-- include when: sessions have run. What worked, with evidence, so the next iteration does not break it. -->

## Hypotheses
<!-- include when: sessions have run. Each `H-n`: confirmed, refuted or unsettled, with the task, count or `P-n` behind it. -->
