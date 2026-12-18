# Research record

This folder is the research record: the studies the team ran, their pseudonymised fieldwork, and what the team knows about its users with how firmly it knows it. Echo, the UX Researcher, keeps it; any agent or person can read it without Echo. The PRD, `EXPERIENCE.md` and later studies cite its knowledge items by id (`K-12`).

It holds no names, contacts or signed consent forms: participants are `#id` only, and the name-to-id table stays with the person who recruited, outside this folder. Whether it goes in version control is the team's call.

## Layout

- `knowledge/K-<n>-<slug>.md`: one claim about users that outlives a study. Frontmatter `id`, `title`, `domain`, `confidence` (`low`, `medium`, `high`, `established`), `origin` (`field`, `secondary`, `expert`), `status` (`draft`, `validated`, `to-recheck`), `studies` (how many), `last_confirmed` (YYYY-MM-DD), `sources` (study slugs). Sections Claim, Evidence (counts, `#id` quotes, sources with URL and date), What this does not say, History (dated changes, contradictions included). Ids are never reused.
- `domains/<slug>.md`: one page per lasting subject (billing, onboarding): a table of its items with confidence and status, and a few lines on what is known, shaky and unexplored. The prose says what the table says.
- `studies/<study-slug>/<study-slug>.md`: the study card. Question and decision, method, desk research choice (full, express or none), stage (`planned`, `fieldwork`, `analysis`, `reported`, `closed`), quotas against sessions done, participants as `#id · profile · permissions`, hypotheses with their verdict, Documents (path and status of each), Knowledge (ids produced) and `## Decisions` (the decision log, kept after the study closes).
- `studies/<study-slug>/sessions/<E|T><nn>-p<id>.md`: one pseudonymised note per interview (`E`) or test session (`T`), what was said apart from what was done, with the permissions given.
- `studies/<study-slug>/data/`: survey exports, card-sort and tree-test results, without contact columns.
- `sources.md`: public sources worth reusing, graded A to D, with URL and the date read.

## Rules

- Knowledge items and domain pages say what is true now; a change of mind goes to History, never over it.
- A study ends when its knowledge is distilled here, not when its report is written.
- Knowledge whose `last_confirmed` is over twelve months old is due for a recheck the next time a study touches its domain.

## Where this project differs

When the project's AGENTS.md says where research material goes, its rules win. Note each difference here.
