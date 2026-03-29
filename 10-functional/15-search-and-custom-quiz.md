# Search and Custom Quiz

## Search overview

Search is keyword-only and must not use semantic matching.

Allowed search technology:
- PostgreSQL full-text search using lexical tokens
- trigram matching for typo tolerance and partial terms

Forbidden search behavior:
- embeddings
- vector similarity
- LLM-mediated query expansion
- "related topics" generated from model inference at query time

## Searchable fields

Search indexes these approved published fields only:
- course title
- block title
- week title
- lecture title
- note section topic title
- note section body text
- note section callout text
- note section search excerpt
- high-yield summary item text
- question stem
- question explanations

Search does not index:
- raw transcript
- raw slide text not present in approved notes/questions
- unpublished content
- superseded versions in normal student queries

## Search result types

Two result types are returned:
- `topic_result`
- `question_result`

### Topic result payload
- note section id
- topic title
- excerpt snippet
- lecture path metadata
- high-yield flag
- counts of linked questions by type
- deep link to lecture section
- `practice_this_topic` action

### Question result payload
- question id
- question type
- question stem snippet
- lecture path metadata
- high-yield flag
- deep link to the question's lecture context

## Search ranking rules

Ranking order, highest to lowest:
1. exact topic title match
2. topic title prefix match
3. topic title token match
4. note-section body match
5. question stem match
6. explanation match

Tie-breakers:
- high-yield content ranks above non-high-yield content
- current active lecture versions rank above any internal non-student-visible records
- more exact lexical matches beat broader trigram matches

## Search filters

Student-visible filters:
- course
- block
- week
- lecture
- result type: topics, questions, all
- question type: A, B, C, all
- high-yield only: on/off

## Flow: run a search

Steps:
1. User enters a keyword query.
2. System normalizes whitespace and case.
3. System runs lexical search over indexed approved content.
4. System returns grouped results.

Terminal outcomes:
- results found
- no results
- query too short
- query invalid

## Query validity rules

- minimum query length: 2 visible characters
- maximum query length: 120 visible characters
- empty query is not executed
- only plain keyword strings are supported; advanced query syntax is not part of v1

## No-results behavior

If no results match:
- show zero-results state
- retain query in search bar
- offer clear filters action
- offer jump back to hierarchy browser
- do not fabricate suggestions with AI

## Flow: open a topic result

Steps:
1. User clicks a topic result.
2. System opens the lecture page anchored to that note section.
3. Matching section is visually focused.
4. User may read notes or launch topic practice.

Terminal outcomes:
- section opened
- section missing because version changed -> redirect to lecture notes top with notice

## Flow: open a question result

Steps:
1. User clicks a question result.
2. System opens the lecture question view and scrolls to the question card.

Terminal outcomes:
- question opened
- question not available because lecture version changed -> show lecture question list with notice

## Custom quiz overview

A custom quiz is assembled only from already-approved questions.

A custom quiz never:
- calls an LLM
- generates new questions
- edits question text
- includes unpublished content

## Quiz builder inputs

The custom quiz builder accepts:
- hierarchy scope
- optional note section ids
- optional explicit question ids
- optional current search result set
- question types filter
- high-yield only flag
- question count
- shuffle on/off

## Supported quiz scopes

A user may build a custom quiz from:
- a single lecture
- multiple lectures in one week
- multiple weeks in one block
- multiple blocks in one course
- any selected combination across the available hierarchy
- the current search result set
- one selected topic or multiple selected topics

## Flow: create a custom quiz from the builder

Steps:
1. User opens quiz builder.
2. User chooses scope and filters.
3. User chooses requested question count.
4. System computes the eligible approved pool.
5. If eligible pool is empty, stop.
6. System assembles an immutable quiz snapshot.
7. User starts the quiz.

Terminal outcomes:
- quiz created
- no matching questions
- requested count reduced to available count

## Quiz assembly rules

1. Start from approved published question pool only.
2. Apply hierarchy scope filters.
3. Apply topic-section filters if present.
4. Apply question-type filters.
5. Apply high-yield filter if enabled.
6. Remove duplicates by question id.
7. If requested count exceeds remaining pool, use all remaining questions.
8. If shuffle is on, randomize order using stored seed.
9. Persist the selected question ids as the quiz snapshot.

## Type-balancing rules

If the user selected `all` question types:
- preserve the natural mix of the filtered pool
- if at least one question of each available selected type exists, the assembled quiz must include at least one of each type until the requested count is exhausted

If the user selected explicit types:
- include only the selected types

## Flow: create a custom quiz from search results

Steps:
1. User runs a search.
2. User clicks `Practice matched topics` or `Practice this topic`.
3. Builder opens pre-filled with the matched topic section ids and current filters.
4. User may change question types, high-yield flag, scope, count, and shuffle.
5. System assembles the quiz.

Terminal outcomes:
- quiz created
- no matching questions
- search selection stale because version changed -> refresh builder from latest matching content

## Quiz attempt states

Allowed states:
- `in_progress`
- `submitted`
- `abandoned`

Rules:
- answers autosave after each submission within the quiz
- a quiz with no activity for 24 hours becomes `abandoned`
- abandonment is enforced lazily on the next quiz read or quiz write request; no background job is required in v1
- an abandoned quiz is not resumable
- an in-progress quiz may be resumed before it becomes abandoned

## Flow: take a custom quiz

Steps:
1. User opens an in-progress or newly created quiz.
2. System shows one question at a time or a paginated list, depending on UI implementation.
3. User answers questions.
4. Each answer creates a quiz-item attempt record.
5. User may review explanations after each submission.
6. User may tag questions while reviewing.
7. User submits the full quiz.

Terminal outcomes:
- quiz submitted
- quiz abandoned after inactivity
- user exits and resumes before abandonment

## Quiz submission rules

On submit:
- compute score summary
- freeze the quiz attempt state as `submitted`
- retain the immutable question order and answers
- allow review of explanations and personal results
- do not mutate the underlying question content

## Topic-practice rules

`Practice this topic` uses only questions linked to the chosen topic section ids.

Question linkage rules:
- every question must have one `primary_topic_key`
- a question may also have zero or more `secondary_topic_keys`
- topic-practice may include both primary and secondary matches unless the builder explicitly requests primary-only behavior
- v1 defaults to both primary and secondary matches

## High-yield only behavior

If `high_yield_only = true`:
- only questions with stored `high_yield = true` are eligible
- topic results and question results may display their high-yield flag
- if no high-yield questions exist for the selected scope, the builder must return `no matching questions`
