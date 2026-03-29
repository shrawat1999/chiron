# User and Admin Data Contracts

## Entity: `profile`

Purpose:
- local app-side user record synced from Supabase Auth

Identity:
- `profile_id` UUID, same as auth user id

Required fields:
- `profile_id`
- `email`
- `email_domain`
- `auth_provider` in `{email_password, google}`
- `role` in `{admin, user, beta_user, test_user}`
- `approval_state` in `{email_unverified, approved, pending_admin_approval, rejected}`
- `email_verified_at` nullable
- `created_at`
- `updated_at`
- `last_login_at` nullable

Rules:
- profile row must exist for every authenticated user seen by the app
- role defaults to `user`
- approval state gates access independently of role

## Entity: `account_access_request`

Purpose:
- queue item for verified but non-auto-approved users

Identity:
- `access_request_id`

Required fields:
- `access_request_id`
- `profile_id`
- `email`
- `email_domain`
- `requested_at`
- `state` in `{pending, approved, rejected}`
- `decided_at` nullable
- `decided_by_profile_id` nullable
- `decision_note` nullable

Rules:
- only one open `pending` request per profile
- resolution must stay consistent with `profile.approval_state`

## Entity: `role_change_audit`

Purpose:
- audit trail for admin role changes

Required fields:
- `role_change_audit_id`
- `target_profile_id`
- `previous_role`
- `new_role`
- `changed_by_profile_id`
- `changed_at`

## Entity: `question_study_tag`

Purpose:
- user-private per-question tag state

Identity:
- unique by `(profile_id, question_id)`

Required fields:
- `profile_id`
- `question_id`
- `tag` in `{redo, reviewing, relearned, none}`
- `updated_at`

Rules:
- exactly one current tag value per user per question
- setting a new tag overwrites the old value
- store one row only when tag is not `none`
- treat a missing row as `none`

## Entity: `question_attempt`

Purpose:
- immutable submitted answer record

Identity:
- `question_attempt_id`

Required fields:
- `question_attempt_id`
- `profile_id`
- `question_id`
- `lecture_version_id`
- `attempt_mode` in `{lecture_practice, custom_quiz}`
- `custom_quiz_attempt_id` nullable
- `selected_option_key`
- `is_correct`
- `started_at`
- `submitted_at`
- `duration_ms`
- `answer_changed_before_submit` boolean
- `created_at`

Rules:
- one submitted answer = one row
- multiple attempts per user per question are allowed over time

## Entity: `custom_quiz`

Purpose:
- immutable snapshot of a filtered approved question pool

Identity:
- `custom_quiz_id`

Required fields:
- `custom_quiz_id`
- `profile_id`
- `created_at`
- `source_scope_json`
- `requested_question_count`
- `actual_question_count`
- `question_type_filter`
- `high_yield_only`
- `shuffle`
- `seed`
- `status` in `{in_progress, submitted, abandoned}`
- `last_activity_at`

Rules:
- content snapshot is fixed at creation time
- quiz does not change when lecture versions later change

## Entity: `custom_quiz_question`

Purpose:
- ordered list of question ids in a custom quiz snapshot

Identity:
- unique by `(custom_quiz_id, sort_order)`

Required fields:
- `custom_quiz_id`
- `question_id`
- `sort_order`

## Entity: `custom_quiz_item_attempt`

Purpose:
- quiz-local submitted answer for one quiz question

Identity:
- `custom_quiz_item_attempt_id`

Required fields:
- `custom_quiz_item_attempt_id`
- `custom_quiz_id`
- `question_id`
- `profile_id`
- `selected_option_key`
- `is_correct`
- `started_at`
- `submitted_at`
- `duration_ms`
- `answer_changed_before_submit`

Rules:
- every custom quiz answer must also be written to `question_attempt`
- every custom quiz answer must also be written to `custom_quiz_item_attempt`
- `question_attempt` is the source for cross-mode analytics
- `custom_quiz_item_attempt` is the source for quiz reconstruction

## Entity: `report`

Purpose:
- content issue report submitted by a user

Identity:
- `report_id`

Required fields:
- `report_id`
- `reporter_profile_id`
- `target_type` in `{lecture, note_section, question}`
- `target_id`
- `lecture_version_id`
- `issue_type`
- `comment` nullable
- `state` in `{open, in_review, resolved, dismissed}`
- `created_at`
- `updated_at`
- `resolved_by_profile_id` nullable
- `resolution_note` nullable

Allowed `issue_type`:
- `incorrect_answer`
- `misleading_explanation`
- `outside_lecture_scope`
- `typo_or_formatting`
- `broken_image`
- `missing_content`
- `duplicate_question`
- `other`

Rules:
- one user may not have more than one open report with the same `(target_type, target_id, issue_type)` combination
- `comment` is required if `issue_type = other`

## Search state rule

Search state is not persisted as a standalone entity in v1.
Search state lives only in URL params and analytics events.


## Entity: `import_session`

Purpose:
- track one server-side upload/finalize lifecycle for a lecture package

Identity:
- `import_session_id`

Required fields:
- `import_session_id`
- `created_at`
- `created_by_operator_identity`
- `lecture_slug`
- `status` in `{created, asset_upload_in_progress, assets_uploaded, finalize_requested, committed, failed}`
- `package_hash`
- `notes_hash`
- `question_set_hash`
- `approval_manifest_hash`
- `committed_lecture_version_id` nullable
- `failure_reason` nullable

Rules:
- one import session commits at most one lecture version
- a committed or failed session is terminal

## Entity: `import_operator_audit`

Purpose:
- record which admin uploaded which lecture version

Required fields:
- `import_operator_audit_id`
- `lecture_version_id`
- `operator_profile_id`
- `import_session_id`
- `created_at`

## Sensitive-data rule

These entities are never visible to non-admin users except their own rows where allowed:
- `profile`
- `account_access_request`
- `role_change_audit`
- `question_study_tag`
- `question_attempt`
- `custom_quiz`
- `custom_quiz_question`
- `custom_quiz_item_attempt`
- `report`
- `import_operator_audit`
