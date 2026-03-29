# Content Data Contracts

## Contract style

Each entity below defines:
- purpose
- identity
- required fields
- mutability
- owner

Cloud content entities are immutable after lecture-version upload unless explicitly marked otherwise.

## Entity: `course`

Purpose:
- top-level content container

Identity:
- `course_id` UUID
- `course_slug` unique

Required fields:
- `course_id`
- `course_slug`
- `course_title`
- `course_sort_order`
- `is_active`
- `created_at`
- `updated_at`

Mutability:
- mutable by admin operational tools
- not user-editable

Owner:
- web app + admin tools

## Entity: `block`

Identity:
- `block_id`
- unique by `(course_id, block_slug)`

Required fields:
- `block_id`
- `course_id`
- `block_slug`
- `block_title`
- `block_sort_order`
- `is_active`
- `created_at`
- `updated_at`

## Entity: `week`

Identity:
- `week_id`
- unique by `(block_id, week_slug)`

Required fields:
- `week_id`
- `block_id`
- `week_slug`
- `week_title`
- `week_sort_order`
- `is_active`
- `created_at`
- `updated_at`

## Entity: `lecture`

Identity:
- `lecture_id`
- unique by `(week_id, lecture_slug)`

Required fields:
- `lecture_id`
- `week_id`
- `lecture_slug`
- `lecture_title`
- `lecture_date`
- `lecturer_display_name`
- `lecture_sort_order`
- `is_active`
- `created_at`
- `updated_at`

Rules:
- no lecture may belong to more than one week
- lecture identity is stable across versions

## Entity: `lecture_version`

Purpose:
- immutable approved lecture package version

Identity:
- `lecture_version_id`
- unique by `(lecture_id, version_number)`

Required fields:
- `lecture_version_id`
- `lecture_id`
- `version_number`
- `status` in `{active_published, superseded}`
- `package_hash`
- `notes_hash`
- `question_set_hash`
- `approval_manifest_hash`
- `validation_summary`
- `uploaded_at`
- `uploaded_by_profile_id`
- `superseded_at` nullable
- `superseded_by_version_id` nullable

Rules:
- only one `active_published` row per lecture
- upload of a newer version supersedes the previous active one in one transaction

## Entity: `note_section`

Purpose:
- topic-level study unit and primary search anchor

Identity:
- `note_section_id`
- unique by `(lecture_version_id, topic_key)`

Required fields:
- `note_section_id`
- `lecture_version_id`
- `topic_key`
- `topic_title`
- `sort_order`
- `body_markdown`
- `search_excerpt`
- `high_yield`
- `created_at`

Rules:
- immutable after upload
- rendered only from the active lecture version for students

## Entity: `note_callout`

Identity:
- `note_callout_id`

Required fields:
- `note_callout_id`
- `note_section_id`
- `callout_type`
- `label`
- `text`
- `sort_order`

Allowed `callout_type`:
- `lecturer_stressed`
- `key_distinction`
- `clinical_correlate`
- `figure_takeaway`
- `mnemonic_from_lecturer`

## Entity: `note_figure`

Purpose:
- inline visual attached to a note section

Identity:
- `note_figure_id`

Required fields:
- `note_figure_id`
- `note_section_id`
- `storage_path`
- `sort_order`
- `alt_text`
- `legend_text`
- `source_slide_ref`
- `is_primary`
- `created_at`

Rules:
- `legend_text` must stay lecture-bound
- storage lives in a private bucket

## Entity: `high_yield_summary_item`

Identity:
- `summary_item_id`

Required fields:
- `summary_item_id`
- `lecture_version_id`
- `sort_order`
- `label`
- `text`
- `linked_topic_key`
- `high_yield = true`

## Entity: `question`

Purpose:
- immutable published study question

Identity:
- `question_id`

Required fields:
- `question_id`
- `lecture_version_id`
- `question_type` in `{A, B, C}`
- `sort_order`
- `high_yield`
- `primary_topic_key`
- `secondary_topic_keys` array
- `stem`
- `correct_option_key`
- `correct_explanation`
- `wrong_option_explanations_json`
- `lecturer_stressed_flag`
- `created_at`

Rules:
- immutable after upload
- exactly one correct option
- wrong-option explanations must cover the four incorrect options

## Entity: `question_option`

Identity:
- `question_option_id`

Required fields:
- `question_option_id`
- `question_id`
- `option_key` in `{A, B, C, D, E}`
- `option_text`
- `sort_order`

Rules:
- every question must have exactly five options with one row for each option key

## Topic linkage rule

Topic linkage is stored directly on `question`:
- `primary_topic_key` as a single string
- `secondary_topic_keys` as a text array

A separate join table is not used in v1.

## Entity: `content_import_asset`

Purpose:
- record uploaded approved assets attached to a lecture version

Required fields:
- `content_import_asset_id`
- `lecture_version_id`
- `asset_kind`
- `storage_path`
- `sha256`
- `byte_size`

Allowed `asset_kind`:
- `lecture_package_json`
- `note_figures_zip`
- `note_bundle_json`
- `question_set_json`
- `approval_manifest_json`
- `validation_summary_json`

## Cloud content mutability summary

Immutable after upload:
- lecture_version
- note_section
- note_callout
- note_figure
- high_yield_summary_item
- question
- question_option
- content_import_asset

Mutable operational metadata:
- course
- block
- week
- lecture
