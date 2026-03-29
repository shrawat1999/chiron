# Acceptance Matrix

| Use case | Primary spec refs | Required terminal outcomes |
|---|---|---|
| Email/password sign-up | `10-functional/11-auth-and-access.md` | verification required, auto-approved, queued, duplicate-account, delivery failure |
| Google sign-up/sign-in | `10-functional/11-auth-and-access.md` | auto-approved, queued, unverified-email block, oauth failure |
| Verified RFUMS-domain user enters app | `10-functional/11-auth-and-access.md` | approved access |
| Verified non-RFUMS user enters queue | `10-functional/11-auth-and-access.md` | pending approval page |
| Admin approves pending user | `10-functional/16-admin-web-workflows.md` | approved |
| Admin rejects pending user | `10-functional/16-admin-web-workflows.md` | rejected |
| Rejected user signs in | `10-functional/11-auth-and-access.md` | rejected page only |
| Forgot password | `10-functional/11-auth-and-access.md` | reset initiated, reset completed, invalid-link error |
| Browse course -> block -> week -> lecture | `10-functional/14-student-study-workflows.md` | lecture opened, no-content state |
| Read lecture notes | `10-functional/14-student-study-workflows.md` | notes rendered, report opened, practice-topic launched |
| Inline figure expansion | `10-functional/14-student-study-workflows.md` | figure expanded |
| Answer lecture-practice question | `10-functional/14-student-study-workflows.md` | attempt saved, explanation shown, report opened, tag changed |
| Filter lecture questions | `10-functional/14-student-study-workflows.md` | filtered list, no-match state |
| Tag question as redo/reviewing/relearned | `10-functional/14-student-study-workflows.md` | tag updated or cleared |
| Search topic/question keyword | `10-functional/15-search-and-custom-quiz.md` | results, no-results, invalid-query |
| Open topic search result | `10-functional/15-search-and-custom-quiz.md` | anchored note section, stale-link fallback |
| Open question search result | `10-functional/15-search-and-custom-quiz.md` | question opened, stale-link fallback |
| Practice from topic result | `10-functional/15-search-and-custom-quiz.md` | quiz created, no-match state |
| Build custom quiz from lecture scope | `10-functional/15-search-and-custom-quiz.md` | quiz created, reduced-count notice, no-match state |
| Build custom quiz from search scope | `10-functional/15-search-and-custom-quiz.md` | quiz created, no-match state |
| Resume in-progress quiz | `10-functional/15-search-and-custom-quiz.md` | resumed |
| Submit custom quiz | `10-functional/15-search-and-custom-quiz.md` | submitted summary |
| Leave quiz idle for 24h | `10-functional/15-search-and-custom-quiz.md` | abandoned |
| Submit question report | `10-functional/14-student-study-workflows.md` | report created, duplicate-open-report blocked |
| Submit note-section report | `10-functional/14-student-study-workflows.md` | report created |
| Admin triages report | `10-functional/16-admin-web-workflows.md` | in_review, resolved, dismissed |
| Admin views analytics | `10-functional/16-admin-web-workflows.md` | dashboards render or empty state |
| Local CLI init | `10-functional/13-admin-local-cli-workflow.md` | workspace_created, workspace_invalid |
| Local normalization | `10-functional/13-admin-local-cli-workflow.md` | assets_normalized, normalization_failed |
| Local transcription | `10-functional/13-admin-local-cli-workflow.md` | transcribed, transcription_failed |
| Generate lecture map | `10-functional/13-admin-local-cli-workflow.md`, `30-prompts/32-prompt-lecture-map.md` | lecture_map_generated, lecture_map_failed |
| Generate note bundle | `10-functional/13-admin-local-cli-workflow.md`, `30-prompts/33-prompt-note-bundle.md` | notes_generated, notes_generation_failed |
| Generate question set | `10-functional/13-admin-local-cli-workflow.md`, `30-prompts/34-prompt-question-set.md` | questions_generated, questions_generation_failed |
| Validate package | `10-functional/13-admin-local-cli-workflow.md`, `30-prompts/35-prompt-package-validator.md` | review_ready, validation_blocked |
| Repair package | `30-prompts/36-prompt-package-repair.md` | repaired package requiring revalidation |
| Local approval | `10-functional/13-admin-local-cli-workflow.md` | approved_local, rejected_local |
| Upload approved package | `20-contracts/26-api-contracts-import.md` | committed, upload_failed, duplicate_package conflict |
| Supersede old lecture version | `10-functional/12-content-hierarchy-and-lecture-model.md` | prior version superseded |
| Admin content inventory view | `10-functional/16-admin-web-workflows.md` | inventory shown or empty state |
