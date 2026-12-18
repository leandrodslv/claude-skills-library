---
title: ""
template: research-plan
label: "Research Plan"
version: 1.0.0
category: plan
description: "A user research plan: the decision, testable hypotheses ranked by risk and certainty, method, participants."
not_for: "Testing demand with a pass mark (`experiment`); market or competitor analysis (`bmad-agent-analyst`); the instrument itself (`interview-guide`, `survey`, `usability-test`)."
agents: [bmad-agent-ux-researcher]
order: fixed
facilitation_order: [decision-and-questions, what-we-already-know, hypotheses, method, desk-research, participants, schedule-and-deliverables, out-of-scope]
guidance: guidance-research.md
rubric: rubric-research-plan.md
view: always
status: draft
created: ""
updated: ""
---

<!-- purpose: Let a stakeholder approve a study before anyone is recruited: what it will settle, how, with whom, and what it will not cover. During fieldwork it filters what to dig into; at the readout it reminds everyone what the study could and could not say. -->

<!-- stance: A lead researcher who asks what decision the study serves before discussing method, and who refuses to spend fieldwork on what the team already knows. Push the user from a solution in disguise ("users want a simulator") back to the need ("they cannot estimate their yearly bill"). Recommend; the user decides. -->

<!-- opening: The decision this research should inform and what the user already believes. Read the research record's domain page and knowledge items on the topic first, and open by saying what is known, how firmly, and what has never been explored. -->

<!-- inputs: The research record (`domains/`, `knowledge/`, earlier study cards); any brief, PRD or analytics the user points to. Only the user knows the decision, the deadline, the budget, who can be reached, and which of time, budget or scope is not negotiable. -->

<!-- writing:
  - One to two pages. Hypotheses in a table; everything else in short lines.
-->

<!-- done when: A stakeholder could approve or refuse the study from this page alone, and every planned question, task or survey item can be traced to a hypothesis or research question. -->

<!-- next: The instrument that fits the method (`secondary-research` first when chosen, then `interview-guide`, `survey` or `usability-test`), and the study card updated to `planned`. -->

# {title}

## Decision and questions
<!-- The decision to inform, the risk of not learning it, one main research question and two or three sub-questions as `RQ-n`. A question that would not change the decision is cut. Done when each `RQ-n` could come back answered or clearly open. -->

## What we already know
<!-- From the research record: knowledge items on the topic as `handle (K-n)` with confidence and status, what needs reconfirming (stale or `to-recheck`), what was never explored. "Uncharted" is a valid answer. When an item already answers a question at high confidence, say the study should drop that question. -->

## Hypotheses
<!-- Lean UX statements: "We believe [about users or behaviour]. We will know when [observed, heard or measured signal]." Table: id `H-n`, belief, signal, risk if wrong (1-5), current certainty (low, medium, high, from the record), evidence already held, priority, how it is tested, status (to test, out of study). diagram: a 2x2 you draw, risk if wrong against certainty, each `H-n` placed; risky and uncertain first. A hypothesis that contains a solution is rewritten around the need. Done when the top-priority hypotheses are the risky, uncertain ones and each could be proven wrong. -->

## Method
<!-- The method and why, from the question and the project stage: understanding why (interviews), measuring how many (survey), who and why (survey then interviews), whether it works (usability test), structure (card sort, tree test), a first impression or a choice (five-second, preference test). Say what the method cannot tell. An opinion on an interface without users is Sally's `ux-audit`, not this study. Done when the method answers the priority hypotheses and the user knows its limit. -->

## Desk research
<!-- The user's choice: full, express or none, with Echo's recommendation and reason (recommended when the domain is uncharted or touches a market or regulation; express when the record holds a few low or medium items; probably unneeded when high items are recent). It can still be asked for until fieldwork starts. The user must pick one of: full, express, none. -->

## Participants
<!-- Profiles chosen on behaviour, not demographics; quotas per profile (three to five per profile in qualitative work), one resistant profile, one inclusion quota (see `inclusive-research`), replacements (about 20%), recruitment channel, incentive. No names. Done when someone could brief a recruiter from it. -->

## Schedule and deliverables
<!-- Desk research, preparation, fieldwork, analysis (at least three hours per hour of session), readout. Deliverables: synthesis with `INS-n` insights, readout, knowledge distilled into the record. -->

## Out of scope
<!-- What the study will not try to learn or evaluate, which protects it from confirmation bias. -->
