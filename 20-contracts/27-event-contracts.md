# Event Contracts

## Purpose

This catalog defines every analytics event v1 is allowed to emit. No unnamed analytics events should be added without extending this file.

## Base event envelope

Every event row must include:
- `event_id`
- `event_name`
- `profile_id` nullable for unauthenticated auth screens
- `occurred_at`
- `session_id`
- `request_id` nullable
- `route`
- `context_json`

## Event names

### Auth and access
- `auth_signup_started`
- `auth_signup_completed`
- `auth_login_completed`
- `auth_verification_required_viewed`
- `auth_pending_approval_viewed`
- `auth_rejected_viewed`
- `auth_password_reset_requested`
- `auth_password_reset_completed`

### Browse and notes
- `hierarchy_node_opened`
- `lecture_opened`
- `note_section_viewed`
- `note_figure_expanded`
- `high_yield_summary_viewed`

### Search
- `search_submitted`
- `search_results_viewed`
- `search_result_clicked`

### Lecture-practice questions
- `question_view_started`
- `question_option_selected`
- `question_attempt_submitted`
- `question_explanation_viewed`
- `question_tag_changed`

### Custom quizzes
- `custom_quiz_builder_opened`
- `custom_quiz_created`
- `custom_quiz_opened`
- `custom_quiz_question_started`
- `custom_quiz_question_submitted`
- `custom_quiz_submitted`
- `custom_quiz_abandoned`

### Reports
- `report_opened`
- `report_submitted`

### Admin
- `admin_pending_queue_viewed`
- `admin_user_approved`
- `admin_user_rejected`
- `admin_role_changed`
- `admin_report_state_changed`
- `admin_analytics_viewed`

## Required payloads by event

### `search_submitted`
Required `context_json` fields:
- `query`
- `result_type_filter`
- `question_type_filter`
- `high_yield_only`
- `scope_filters`

### `search_results_viewed`
Required fields:
- `query`
- `topic_result_count`
- `question_result_count`

### `search_result_clicked`
Required fields:
- `query`
- `result_kind`
- `target_id`
- `target_lecture_version_id`
- `rank_position`

### `note_section_viewed`
Required fields:
- `lecture_version_id`
- `note_section_id`
- `topic_key`
- `high_yield`

### `question_view_started`
Required fields:
- `question_id`
- `lecture_version_id`
- `question_type`
- `attempt_mode`

### `question_option_selected`
Required fields:
- `question_id`
- `selected_option_key`
- `attempt_mode`

### `question_attempt_submitted`
Required fields:
- `question_attempt_id`
- `question_id`
- `lecture_version_id`
- `question_type`
- `attempt_mode`
- `selected_option_key`
- `is_correct`
- `duration_ms`
- `answer_changed_before_submit`
- `custom_quiz_id` nullable

### `question_tag_changed`
Required fields:
- `question_id`
- `previous_tag`
- `new_tag`

### `custom_quiz_created`
Required fields:
- `custom_quiz_id`
- `requested_question_count`
- `actual_question_count`
- `question_type_filter`
- `high_yield_only`
- `shuffle`
- `scope_summary`

### `custom_quiz_question_submitted`
Required fields:
- `custom_quiz_id`
- `question_id`
- `selected_option_key`
- `is_correct`
- `duration_ms`

### `custom_quiz_submitted`
Required fields:
- `custom_quiz_id`
- `answered_count`
- `correct_count`
- `percent_correct`

### `report_submitted`
Required fields:
- `report_id`
- `target_type`
- `target_id`
- `lecture_version_id`
- `issue_type`

## Derived aggregates required in v1

### Question aggregate
Stored or queryable metrics:
- total attempts
- unique users
- first-attempt percent correct
- all-attempt percent correct
- median duration
- option distribution
- open report count
- tag distribution

### Lecture aggregate
- note section views
- figure expands
- search clicks into lecture
- question attempts by type
- custom quiz inclusions
- report counts

### Search aggregate
- queries executed
- no-result rate
- click-through rate by query

## Privacy rules

- user-facing v1 does not require classwide aggregate analytics display
- admin analytics may aggregate across all users
- event payloads must not include transcript text
- event payloads must not include raw slide contents
