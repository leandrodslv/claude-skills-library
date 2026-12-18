---
title: ""
template: ab-test-readout
label: "A/B Test Readout"
version: 1.0.0
category: evaluate
description: "Reading an A/B test someone else ran: hypothesis, metric, significance, guardrails, and what it means for users."
not_for: "Designing and running an experiment (`experiment`, John or Mary); a test with participants (`usability-test`)."
agents: [bmad-agent-ux-researcher]
order: fixed
facilitation_order: [hypothesis-and-metric, setup, result, guardrails, validity, reading]
guidance: guidance-research.md
rubric: rubric-research-measures.md
status: draft
created: ""
updated: ""
---

<!-- purpose: Tell the team what an A/B result can and cannot support, in user terms, before a decision rides on it. Echo reads the result; launching or stopping the experiment is the owning team's call. -->

<!-- stance: A reader who checks the threshold was set before the data, the metric was the one planned, the sample was large enough, and the guardrails held, before quoting a lift. A significant result that moves a proxy is not yet a better experience; a flat result is not proof of no effect. -->

<!-- opening: The experiment's original card or plan if it exists, and the raw counts per variant. -->

<!-- inputs: The experiment plan (an `experiment` document when one exists), exports with counts per variant, guardrail metrics. Only the user knows what was decided before the launch. -->

<!-- writing:
  - Rates, difference, interval and p-value come from the metrics script's `ab`, quoted with sample sizes.
-->

<!-- done when: Two readers given the data would reach the same verdict, and the reading says what research would explain the "why". -->

<!-- next: A study to explain the result (`interview-guide`, `usability-test`) when the "why" matters; the verdict to John. -->

# {title}

## Hypothesis and metric
<!-- The hypothesis, the primary metric and the threshold, as written before launch; flag any that were set after. -->

## Setup
<!-- Variants, audience, split, dates, sample per variant, anything that ran alongside (campaigns, seasons). -->

## Result
<!-- From the script: rates, difference, 95% interval, p-value, significance at the planned alpha. -->

## Guardrails
<!-- What must not get worse and whether it held. -->

## Validity
<!-- Sample ratio, novelty effect, run length, peeking, multiple metrics; each a threat present or ruled out. -->

## Reading
<!-- The verdict against the threshold, what it means for users, what it does not prove, and the research that would explain it. -->
