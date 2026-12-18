# Research record

The outcome is `{record_folder}/knowledge/` telling the truth about what the team knows of its users: each knowledge item a standalone claim with its confidence, its evidence and what it does not say, cited as `K-n` by the PRD, `EXPERIENCE.md` and later studies. A claim promoted on thin evidence spreads into every document that cites it, so confidence follows the scale below and nothing is validated without the user.

## What you cannot infer

- Layout, names and frontmatter are the ones `{record_folder}/README.md` gives. Run `uv run "{skill-root}/scripts/research_record.py" scan --record "{record_folder}"` first: it gives the items, the next free id, drafts, stale items and problems to fix.
- Asked what the team knows about a topic: read the domain page and its items, then say what is known and how firmly, what needs reconfirming (stale or `to-recheck`), and what was never explored.
- Distilling a closed synthesis, readout or desk research: for each insight, find the item on the same claim.
  - It confirms: add the study to `sources`, raise `studies`, set `last_confirmed`, add the evidence, and raise the confidence only as far as the scale allows. Field evidence on a `secondary` or `expert` item turns its origin to `field`.
  - It contradicts: set `to-recheck`, write the contradiction in History, and raise it with the user. Nothing is deleted.
  - It is new: create the item with the next id, `status: draft`.
- Confidence scale: `low` one study or under three participants; `medium` one sound study of five or more participants, or two converging studies; `high` two or more independent converging studies; `established` three or more, one with a different method (watching people use it counts as different from hearing them tell it). Desk research alone caps at `medium`, expert opinion at `low`, a self-reported survey at `medium` until confirmed by observation.
- Validation is the user's: show the drafts as a list (id, claim, confidence, evidence in one line) and mark `validated` only the ones the user confirms, in that session.
- Update the domain page (table and prose alike) and the study card's Knowledge list whenever an item changes.

## Hand back

What was created, confirmed or contradicted, which drafts wait for validation, and the ids John and Sally can cite now.
