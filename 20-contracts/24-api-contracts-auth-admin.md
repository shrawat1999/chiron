# API Contracts: Auth and Admin

## Notes

- Supabase Auth performs the underlying credential authentication.
- These app contracts cover app-owned server actions and route handlers beyond the raw Supabase SDK calls.
- All admin endpoints require:
  - authenticated session
  - `approval_state = approved`
  - role `admin`

## Endpoint: `POST /api/auth/finalize-session`

Purpose:
- sync local `profile` after any successful sign-in, sign-up callback, or verification callback

Request body:
- empty JSON object

Auth:
- authenticated user required

Behavior:
- reads current auth session user
- upserts `profile`
- computes `email_domain`
- updates `email_verified_at`
- computes `approval_state`
- creates or updates `account_access_request` if needed

Response 200:
```json
{
  "profile_id": "uuid",
  "role": "user",
  "approval_state": "approved",
  "redirect_target": "/app"
}
```

Possible `redirect_target` values:
- `/app`
- `/auth/verify-required`
- `/auth/pending-approval`
- `/auth/rejected`

Failure responses:
- `401` no authenticated session
- `500` sync failure

## Endpoint: `POST /api/auth/resend-verification`

Purpose:
- resend email verification for email/password users

Request body:
```json
{
  "email": "user@example.com"
}
```

Response 200:
```json
{
  "status": "verification_resent"
}
```

Failure responses:
- `400` invalid email
- `429` resend throttled

## Endpoint: `GET /api/admin/pending-users`

Query params:
- `state` optional, default `pending`
- `domain` optional
- `page` optional
- `page_size` optional

Response 200:
```json
{
  "items": [
    {
      "access_request_id": "uuid",
      "profile_id": "uuid",
      "email": "user@example.com",
      "email_domain": "example.com",
      "auth_provider": "google",
      "requested_at": "2026-03-28T12:00:00Z",
      "state": "pending",
      "role": "user"
    }
  ],
  "page": 1,
  "page_size": 50,
  "total": 1
}
```

## Endpoint: `POST /api/admin/pending-users/{accessRequestId}/approve`

Request body:
```json
{
  "decision_note": "optional internal note"
}
```

Response 200:
```json
{
  "access_request_id": "uuid",
  "profile_id": "uuid",
  "approval_state": "approved",
  "resolved_state": "approved",
  "decided_at": "2026-03-28T12:00:00Z"
}
```

Failure responses:
- `404` request not found
- `409` request no longer pending

## Endpoint: `POST /api/admin/pending-users/{accessRequestId}/reject`

Request body:
```json
{
  "decision_note": "optional internal note"
}
```

Response shape mirrors approve, with `approval_state = rejected`.

## Endpoint: `GET /api/admin/users`

Purpose:
- list user profiles for admin management

Query params:
- `role`
- `approval_state`
- `email`
- `page`
- `page_size`

Response 200:
```json
{
  "items": [
    {
      "profile_id": "uuid",
      "email": "user@example.com",
      "role": "user",
      "approval_state": "approved",
      "last_login_at": "2026-03-28T12:00:00Z"
    }
  ],
  "page": 1,
  "page_size": 50,
  "total": 1
}
```

## Endpoint: `POST /api/admin/users/{profileId}/role`

Request body:
```json
{
  "new_role": "beta_user"
}
```

Response 200:
```json
{
  "profile_id": "uuid",
  "previous_role": "user",
  "new_role": "beta_user",
  "changed_at": "2026-03-28T12:00:00Z"
}
```

Failure responses:
- `400` invalid role
- `403` actor not admin
- `409` last-admin protection triggered

## Endpoint: `GET /api/admin/content-inventory`

Purpose:
- read-only content inventory across hierarchy and lecture versions

Query params:
- `course_slug`
- `block_slug`
- `week_slug`
- `lecture_slug`
- `status` optional in `{active_published, superseded}`

Response 200:
```json
{
  "items": [
    {
      "lecture_id": "uuid",
      "lecture_title": "Renal Histology",
      "lecture_version_id": "uuid",
      "version_number": 2,
      "status": "active_published",
      "question_counts": {
        "A": 12,
        "B": 9,
        "C": 5,
        "total": 26
      },
      "uploaded_at": "2026-03-28T12:00:00Z",
      "report_count": 1
    }
  ]
}
```

## Endpoint: `GET /api/admin/reports`

Query params:
- `state`
- `target_type`
- `issue_type`
- `lecture_version_id`
- `page`
- `page_size`

Response 200:
```json
{
  "items": [
    {
      "report_id": "uuid",
      "target_type": "question",
      "target_id": "uuid",
      "lecture_version_id": "uuid",
      "issue_type": "incorrect_answer",
      "state": "open",
      "comment": "optional",
      "reporter_profile_id": "uuid",
      "created_at": "2026-03-28T12:00:00Z"
    }
  ]
}
```

## Endpoint: `POST /api/admin/reports/{reportId}/state`

Request body:
```json
{
  "new_state": "resolved",
  "resolution_note": "internal note"
}
```

Allowed `new_state`:
- `in_review`
- `resolved`
- `dismissed`

Response 200:
```json
{
  "report_id": "uuid",
  "previous_state": "open",
  "new_state": "resolved",
  "updated_at": "2026-03-28T12:00:00Z"
}
```

## Endpoint: `GET /api/admin/analytics/questions`

Query params:
- `lecture_version_id` optional
- `question_id` optional
- `question_type` optional
- `page`
- `page_size`

Response 200:
```json
{
  "items": [
    {
      "question_id": "uuid",
      "lecture_version_id": "uuid",
      "question_type": "B",
      "attempt_count": 120,
      "unique_user_count": 47,
      "first_attempt_percent_correct": 0.62,
      "all_attempt_percent_correct": 0.68,
      "median_duration_ms": 41000,
      "option_distribution": {
        "A": 0.11,
        "B": 0.62,
        "C": 0.18,
        "D": 0.06,
        "E": 0.03
      },
      "open_report_count": 0
    }
  ]
}
```

## Endpoint: `GET /api/admin/analytics/lectures`

Response item fields:
- `lecture_version_id`
- `note_section_view_count`
- `question_attempt_count`
- `question_attempt_count_by_type`
- `custom_quiz_inclusion_count`
- `search_click_count`
- `report_count`

## Error contract

Every app-owned admin endpoint returns this shape on non-2xx:
```json
{
  "error_code": "string_constant",
  "message": "human readable message"
}
```
