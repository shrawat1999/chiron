# Content Hierarchy and Lecture Model

## Hierarchy

The content hierarchy is fixed:

`course -> block -> week -> lecture`

Rules:
- A lecture belongs to exactly one week.
- A week belongs to exactly one block.
- A block belongs to exactly one course.
- A lecture may not belong to multiple weeks, blocks, or courses.
- A lecture may not be cross-listed in v1.

## Required metadata per hierarchy node

### Course
- `course_slug`
- `course_title`
- `course_sort_order`
- `is_active`

### Block
- `block_slug`
- `block_title`
- `course_id`
- `block_sort_order`
- `is_active`

### Week
- `week_slug`
- `week_title`
- `block_id`
- `week_sort_order`
- `is_active`

### Lecture
- `lecture_slug`
- `lecture_title`
- `week_id`
- `lecture_date`
- `lecturer_display_name`
- `lecture_sort_order`
- `is_active`

## Lecture versioning

A lecture has one or more immutable lecture versions.

Rules:
- Only one lecture version may be `active_published` at a time.
- A newer uploaded approved version supersedes the previous active version.
- Superseded versions remain stored for analytics and audit references.
- Student browsing and search must resolve only against the active published version.
- Historical question attempts keep referencing the exact version and exact question ids used at attempt time.

## Lecture version statuses

Allowed cloud statuses:
- `active_published`
- `superseded`

Draft and approval states do not exist in the cloud because approval is local-only.

## Lecture package contents

Every uploaded approved lecture version contains:

- lecture metadata
- note bundle
- high-yield summary
- question set
- figure asset manifest
- approval manifest
- source hashes
- generation metadata
- validation report summary

## Note bundle structure

The note bundle is composed of ordered note sections plus a final high-yield summary.

### Note section required fields
- `note_section_id`
- `topic_key`
- `topic_title`
- `sort_order`
- `body_markdown`
- `search_excerpt`
- `high_yield`
- `callouts[]`
- `figures[]`

### Note section rules
- Sections are ordered and render top-to-bottom.
- Section text must be minimally editorialized.
- Section text must stay lecture-bound.
- Each section must be searchable independently.
- Each section must be the primary anchor target for search results.

## Allowed callout types

Only these callout labels are allowed:
- `lecturer_stressed`
- `key_distinction`
- `clinical_correlate`
- `figure_takeaway`
- `mnemonic_from_lecturer`

Rules:
- `mnemonic_from_lecturer` may be used only if the lecturer explicitly gave a mnemonic.
- Callouts must not introduce outside facts.
- A callout is optional, not required.

## Figure inclusion rules

Figures are included only when all are true:
- the figure is educationally relevant
- the figure is present in the lecture slide files
- the figure is grounded by lecturer commentary, slide labels, or both

Forbidden figure behavior:
- inventing new visual findings
- labeling unlabeled structures from outside knowledge
- adding pathology descriptions not supported by source material

### Figure legend rules
A figure legend may contain:
- what the lecturer explicitly said about the image
- direct on-slide labels that were verbally referenced
- a short figure takeaway if grounded in the lecture

A figure legend may not contain:
- timestamps
- outside textbook explanations
- unlabeled speculative interpretation

## High-yield summary structure

The high-yield summary appears at the end of the notes and consists of ordered high-yield items.

Each item contains:
- `summary_item_id`
- `label`
- `text`
- `linked_topic_key`
- `high_yield = true`

Rules:
- summary items are concise
- summary items must only restate approved lecture content
- summary items should not exceed the lecture's actual emphasis

## Question set structure

A question set contains up to 50 total questions.

Every question contains:
- `question_id`
- `question_type` in `{A, B, C}`
- `sort_order`
- `high_yield`
- `primary_topic_key`
- `secondary_topic_keys[]`
- `stem`
- `options[5]`
- `correct_option_key`
- `correct_explanation`
- `wrong_option_explanations`
- `lecturer_stressed_flag`
- `version_id`

Rules:
- exactly 5 options
- exactly 1 correct option
- questions are immutable once uploaded
- a new lecture version creates new question ids

## Topic unit model

The searchable topic unit is the note section, not the whole lecture.

Each note section owns:
- its own topic key
- its own search excerpt
- its own linked figure list
- zero or more linked questions through `primary_topic_key` or `secondary_topic_keys`

## Search result model

Search results are topic-level and question-level.

### Topic result
Returns:
- course/block/week/lecture metadata
- note section title
- note excerpt snippet
- `high_yield` flag
- counts of linked questions by type
- direct link to the note section anchor
- direct action to practice that topic

### Question result
Returns:
- lecture metadata
- question type
- question stem snippet
- `high_yield` flag
- direct link to the question in its lecture page or quiz-ready filtered view

## Visibility rules

Users may see:
- active published lecture hierarchy
- active published notes
- active published questions
- their own study tags
- their own attempt history

Users may not see:
- superseded lecture versions in normal browse flows
- transcripts
- raw slide uploads
- raw source audio/video
- local draft iterations
- unpublished content

Admins may see:
- content inventory including superseded versions
- lecture version metadata
- validation summaries
- aggregate analytics
