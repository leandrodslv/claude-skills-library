# Intake

The outcome is each piece of fieldwork filed under its study, pseudonymised, and ready for analysis: one note per session in `{record_folder}/studies/<study-slug>/sessions/`, and each export or result file in `{record_folder}/studies/<study-slug>/data/`. Whoever analyses the study reads these notes, never the raw, so each must stand alone: who (`#id` and profile), what was said, what was done, the permissions given, and what to dig into next.

## What you cannot infer

- Session notes go through the `bmad-ingest` skill, with the template `research-interview` for an interview and `usability-session` for a test session, and the study's `sessions/` folder as the notes folder. Name the note `<E|T><nn>-p<id>.md` (`E03-p004.md`), in session order.
- Before anything is written, scan the material for names, emails, phone numbers, employers or any detail that identifies a person. Replace each with the participant's `#id` or a neutral role, and tell the user what was removed. Material that arrives with a signed consent form or a name-to-id table goes back to the user unfiled.
- Record the permissions the session note states (recording, quoting). A participant who refused quoting gets paraphrases only, here and in every later document.
- Verbatims are copied as given, never reworded; the moderator's hot debrief goes under its own heading, apart from the evidence.
- A survey export, card-sort or tree-test result is copied unchanged into `data/`; columns holding contact details are dropped first.
- Update the study card: sessions done against the quota, any participant out of profile, protocol changes, and a strong signal worth raising now.

## Hand back

What was filed where, what was removed for privacy, the count against the quota, and whether the study is ready for synthesis.
