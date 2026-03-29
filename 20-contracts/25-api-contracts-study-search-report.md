# API Contracts: Study, Search, and Report

## Endpoint: `GET /api/search`

Purpose:
- run keyword-only search over approved active content

Query params:
- `q` required
- `course_slug` optional
- `block_slug` optional
- `week_slug` optional
- `lecture_slug` optional
- `result_type` optional in `{topics, questions, all}`
- `question_type` optional in `{A, B, C, all}`
- `high_yield_only` optional boolean
- `page` optional
- `page_size` optional

Success response 200:
```json
{
  "query": "glomerulonephritis",
  "page": 1,
  "page_size": 20,
  "total": 2,
  "topic_results": [
    {
      "result_id": "topic-uuid",
      "note_section_id": "uuid",
      "topic_title": "Rapidly Progressive Glomerulonephritis",
      "excerpt": "Crescent formation was stressed as the key pattern...",
      "high_yield": true,
      "lecture_path": {
        "course_slug": "renal",
        "block_slug": "kidney",
        "week_slug": "week-2",
        "lecture_slug": "glomerular-disease"
      },
      "question_counts": {
        "A": 2,
        "B": 1,
        "C": 1,
        "total": 4
      },
      "href": "/app/renal/kidney/week-2/glomerular-disease?section=rpgn"
    }
  ],
  "question_results": [
    {
      "result_id": "question-uuid",
      "question_id": "uuid",
      "question_type": "C",
      "stem_snippet": "A patient with hematuria and crescents...",
      "high_yield": true,
      "lecture_path": {
        "course_slug": "renal",
        "block_slug": "kidney",
        "week_slug": "week-2",
        "lecture_slug": "glomerular-disease"
      },
      "href": "/app/renal/kidney/week-2/glomerular-disease/questions/C#q-uuid"
    }
  ]
}
```

Validation failures:
- `400` query missing
- `400` query too short
- `400` invalid filter value

## Endpoint: `POST /api/questions/{questionId}/attempt`

Purpose:
- submit one lecture-practice answer

Request body:
```json
{
  "selected_option_key": "B",
  "started_at": "2026-03-28T12:00:00Z",
  "submitted_at": "2026-03-28T12:00:40Z",
  "answer_changed_before_submit": true
}
```

Response 200:
```json
{
  "question_attempt_id": "uuid",
  "question_id": "uuid",
  "is_correct": true,
  "correct_option_key": "B",
  "correct_explanation": "Explanation text",
  "wrong_option_explanations": {
    "A": "Why A is wrong",
    "C": "Why C is wrong",
    "D": "Why D is wrong",
    "E": "Why E is wrong"
  }
}
```

Rules:
- endpoint may only accept questions from active published versions
- if the question became unavailable, return `409`

## Endpoint: `POST /api/questions/{questionId}/tag`

Request body:
```json
{
  "tag": "redo"
}
```

Allowed values:
- `redo`
- `reviewing`
- `relearned`
- `none`

Response 200:
```json
{
  "question_id": "uuid",
  "tag": "redo",
  "updated_at": "2026-03-28T12:00:00Z"
}
```

Behavior:
- `none` clears the stored tag row

## Endpoint: `POST /api/custom-quizzes`

Purpose:
- create a custom quiz snapshot from approved questions

Request body:
```json
{
  "scope": {
    "course_slugs": ["renal"],
    "block_slugs": ["kidney"],
    "week_slugs": [],
    "lecture_slugs": [],
    "note_section_ids": ["uuid"],
    "explicit_question_ids": [],
    "search_query": "glomerulonephritis"
  },
  "question_type_filter": "all",
  "high_yield_only": true,
  "requested_question_count": 10,
  "shuffle": true
}
```

Response 201:
```json
{
  "custom_quiz_id": "uuid",
  "status": "in_progress",
  "requested_question_count": 10,
  "actual_question_count": 7,
  "question_ids": ["uuid1", "uuid2"],
  "resume_href": "/app/custom-quizzes/uuid"
}
```

Failure responses:
- `400` invalid scope
- `404` no matching questions
- `409` stale explicit question ids

## Endpoint: `GET /api/custom-quizzes/{customQuizId}`

Response 200:
```json
{
  "custom_quiz_id": "uuid",
  "status": "in_progress",
  "question_order": [
    {
      "sort_order": 1,
      "question_id": "uuid",
      "question_type": "A",
      "high_yield": true,
      "stem": "Question stem",
      "options": [
        {"option_key": "A", "text": "Option A"},
        {"option_key": "B", "text": "Option B"},
        {"option_key": "C", "text": "Option C"},
        {"option_key": "D", "text": "Option D"},
        {"option_key": "E", "text": "Option E"}
      ]
    }
  ],
  "answered_question_ids": ["uuid"]
}
```

Rules:
- only owner or admin may access a quiz
- on every quiz read, if `status = in_progress` and `last_activity_at` is older than 24 hours, the server must first transition the quiz to `abandoned`
- abandoned quizzes return `status = abandoned`

## Endpoint: `POST /api/custom-quizzes/{customQuizId}/answer`

Request body:
```json
{
  "question_id": "uuid",
  "selected_option_key": "C",
  "started_at": "2026-03-28T12:00:00Z",
  "submitted_at": "2026-03-28T12:00:52Z",
  "answer_changed_before_submit": false
}
```

Response 200:
```json
{
  "custom_quiz_item_attempt_id": "uuid",
  "question_id": "uuid",
  "is_correct": false,
  "correct_option_key": "A",
  "correct_explanation": "Explanation text",
  "wrong_option_explanations": {
    "B": "Why B is wrong",
    "C": "Why C is wrong",
    "D": "Why D is wrong",
    "E": "Why E is wrong"
  }
}
```

Rules:
- before accepting an answer, the server must check whether the quiz has aged into `abandoned`
- accepts answers only while quiz `status = in_progress`
- updates `last_activity_at`

## Endpoint: `POST /api/custom-quizzes/{customQuizId}/submit`

Request body:
```json
{}
```

Response 200:
```json
{
  "custom_quiz_id": "uuid",
  "status": "submitted",
  "summary": {
    "answered_count": 7,
    "correct_count": 5,
    "percent_correct": 0.7143
  }
}
```

Failure responses:
- `409` quiz already submitted
- `409` quiz abandoned

## Endpoint: `GET /api/profile/study-history`

Response 200 fields:
- recent lecture-practice attempts
- recent custom quizzes
- current tags
- counts by tag
- no aggregate class analytics

## Endpoint: `POST /api/reports`

Request body:
```json
{
  "target_type": "question",
  "target_id": "uuid",
  "lecture_version_id": "uuid",
  "issue_type": "incorrect_answer",
  "comment": "optional text"
}
```

Validation rules:
- `comment` required when `issue_type = other`
- duplicate open report by same user and same target/issue type is rejected

Response 201:
```json
{
  "report_id": "uuid",
  "state": "open",
  "created_at": "2026-03-28T12:00:00Z"
}
```

## Lecture-page summary read rule

The lecture page reads the following server-side without a dedicated public API route:
- counts by question type
- counts by current-user tag state
- whether any high-yield questions exist
- current active lecture version id

This is an explicit direct server-side read, not a hidden API.
