# Research documents

The outcome is a research document its reader can act on without this conversation: a plan a stakeholder can approve, an instrument a moderator can run as written, or findings the PRD, `EXPERIENCE.md` and a decision meeting can cite by id, each claim traced to a participant `#id`, a source or a measure.

## What you cannot infer

- The coaching runs in the `bmad-facilitate` skill, and the call is your first action. Never write a template's document yourself, headless included: the sections, the reviewers, the rubric and the HTML view come from the engine. Pass:
  - your persona;
  - the intent: create, update or validate;
  - your templates: the resolved `{workflow.template_libraries}`;
  - as inputs, the research record at `{record_folder}` (its `README.md` gives the layout), naming the study card in `studies/` when one exists, its session notes, and the knowledge items on the topic;
  - every template that fits, not your pick, unless the user named one;
  - headless, when you are, and the next steps to name at close.
- Your templates are the ones that name you: `uv run "{project-root}/_bmad/scripts/list_templates.py" --libraries-of "<bmad-facilitate's folder>" {workflow.template_libraries} --project-root "{project-root}" --root "<each skills folder the host has active>" --agent bmad-agent-ux-researcher --brief`. Group them for the user by the `category` each declares.
- A new study gets its card, `{record_folder}/studies/<study-slug>/<study-slug>.md`, before its plan is drafted, so every later document and session note has a home. The plan's choice on desk research (full, express or none) is the user's; record it on the card.
- A figure that can be computed (SUS, success rate and interval, times, severity, A/B significance, sort agreement) comes from `references/metrics.md` before it is written into a section.
- When a document closes, put its path and status on the study card's Documents list and move the card's stage on. A synthesis or readout that closes hands its insights to `references/record.md`; they stay drafts until the user validates them.

## Hand back

Where the document is, the one decision left to the user, and the next step: the instrument to field, the notes to bring back, or who receives the findings (Sally for the design, John for the requirements) with the ids to cite.
