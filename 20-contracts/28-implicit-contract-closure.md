# Implicit Contract Closure Matrix

This file exists to prove that no functional step in the product relies on an unnamed contract.

| Flow step | State owner | Write contract | Read contract | AI prompt | Notes |
|---|---|---|---|---|---|
| Email/password signup begins | Supabase Auth | Supabase auth signup + `/api/auth/finalize-session` | public auth pages | none | approval still blocked until verified |
| Email verification completes | `profile` + `account_access_request` | `/api/auth/finalize-session` | gated redirect target | none | computes auto-approve vs queue |
| Google OAuth completes | `profile` + `account_access_request` | `/api/auth/finalize-session` | gated redirect target | none | verified email required |
| Pending user approved | `profile`, `account_access_request` | `POST /api/admin/pending-users/{id}/approve` | `GET /api/admin/pending-users` | none | state transition explicit |
| Pending user rejected | `profile`, `account_access_request` | `POST /api/admin/pending-users/{id}/reject` | `GET /api/admin/pending-users` | none | state transition explicit |
| Role changed | `profile`, `role_change_audit` | `POST /api/admin/users/{id}/role` | `GET /api/admin/users` | none | last-admin guard explicit |
| Local workspace init | local manifest | CLI `lecturectl init` | local files | none | local-only state |
| Local normalization | local manifest | CLI `lecturectl normalize` | local derived assets | none | local-only state |
| Local transcription | local transcript artifact | CLI `lecturectl transcribe` | local transcript files | none | uses Whisper, not prompt-driven |
| Lecture map generated | local `lecture_map.json` | CLI `lecturectl generate lecture-map` | local review bundle | `32-prompt-lecture-map.md` | Claude only |
| Note bundle generated | local `note_bundle.json` | CLI `lecturectl generate notes` | local review bundle | `33-prompt-note-bundle.md` | Claude only |
| Question set generated | local `question_set.json` | CLI `lecturectl generate questions` | local review bundle | `34-prompt-question-set.md` | Claude only |
| Package validated | local validation report | CLI `lecturectl validate` | local review bundle | `35-prompt-package-validator.md` | switchable model |
| Package repaired | local package files | CLI repair command | local review bundle | `36-prompt-package-repair.md` | Claude for any content mutation |
| Local approval recorded | local approval manifest | CLI `lecturectl approve` | local review bundle | none | whole-package approval only |
| Import session created | `import_session` | `POST /api/import-sessions` | import-session response | none | machine-secret protected |
| Assets uploaded | storage + `content_import_asset` | signed upload URLs | storage existence checks | none | explicit asset kinds |
| Import finalized | `lecture_version` and content tables | `POST /api/import-sessions/{id}/finalize` | content inventory + lecture pages | none | supersedes prior version atomically |
| Lecture browse | none | none | server-side content read | none | active version only |
| Note section viewed | analytics events | event insert | lecture page SSR/client read | none | note section ids explicit |
| Lecture question answered | `question_attempt` | `POST /api/questions/{id}/attempt` | question explanation payload | none | immutable attempt row |
| Study tag changed | `question_study_tag` | `POST /api/questions/{id}/tag` | lecture pages/profile history | none | one active tag |
| Search run | none + analytics events | `GET /api/search` + event writes | search results | none | keyword-only |
| Topic result opened | none + analytics event | event write only | lecture page deep link | none | topic anchor explicit |
| Custom quiz created | `custom_quiz`, `custom_quiz_question` | `POST /api/custom-quizzes` | `GET /api/custom-quizzes/{id}` | none | no AI generation |
| Custom quiz answer submitted | `custom_quiz_item_attempt` + `question_attempt` | `POST /api/custom-quizzes/{id}/answer` | quiz read endpoint | none | immutable answer rows |
| Custom quiz submitted | `custom_quiz` | `POST /api/custom-quizzes/{id}/submit` | quiz summary | none | terminal state |
| Report submitted | `report` | `POST /api/reports` | admin reports queue | none | target types explicit |
| Report triaged | `report` | `POST /api/admin/reports/{id}/state` | `GET /api/admin/reports` | none | state machine explicit |
| Admin analytics viewed | none + analytics events | none | admin analytics endpoints | none | aggregates defined in event contracts |

## Non-AI declaration

There are no user-facing runtime AI prompts in v1.

All v1 AI execution lives in the local admin CLI pipeline.

## Contract closure rule

If any future feature introduces:
- a new mutable state
- a new AI call
- a new background job
- a new asset type
- a new route action

then this matrix must be extended before implementation begins.
