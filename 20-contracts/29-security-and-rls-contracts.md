# Security and RLS Contracts

## Buckets

Private buckets only:
- `lecture-assets`
- `import-assets`

No lecture content bucket may be public in v1.

## Storage visibility rules

### Student-visible derived assets
- note figure assets may be served only to authenticated approved users
- the server issues short-lived signed URLs after an approved access check
- direct public object URLs are forbidden

### Admin/operator assets
- import artifacts are admin/system only
- raw source media and transcript are not uploaded by default

## Table-level access rules

### Publicly inaccessible to non-approved users
- all lecture content tables
- all question tables
- all search result sources

### User-private tables
- `question_study_tag`
- `question_attempt`
- `custom_quiz`
- `custom_quiz_question`
- `custom_quiz_item_attempt`
- `report` rows where `reporter_profile_id = auth.uid()`

### Admin-only tables or admin-expanded visibility
- `profile`
- `account_access_request`
- `role_change_audit`
- `import_operator_audit`
- all analytics aggregate views
- all report rows
- all lecture version inventory rows

## RLS policy intent by table group

### Content tables
Allowed read:
- authenticated users with `profile.approval_state = approved`
Allowed write:
- service role / server only

Tables:
- `course`
- `block`
- `week`
- `lecture`
- `lecture_version`
- `note_section`
- `note_callout`
- `note_figure`
- `high_yield_summary_item`
- `question`
- `question_option`
- `content_import_asset`

### User-owned study tables
Allowed read/write:
- row owner
- admin
Server/service may also write.

Tables:
- `question_study_tag`
- `question_attempt`
- `custom_quiz`
- `custom_quiz_question`
- `custom_quiz_item_attempt`

### Reports
Allowed create:
- approved authenticated users
Allowed read:
- row owner and admin
Allowed update:
- admin only

### Profile and access-request tables
Allowed read/update:
- admin
Allowed read:
- row owner for own `profile`
Allowed write:
- server/service only for approval-state transitions

## Import security

Import endpoints must require:
- machine shared secret
- server-side verification of approval manifest
- schema validation before database writes

The browser app must never receive:
- machine shared secret
- service-role key
- import signed URLs for admin CLI sessions unless the requester is a valid import client

## Route-guard security

- protected content must fail closed
- admin routes require both approval and admin role
- pending or rejected users must not receive lecture payloads in initial server render
- stale client-side caches must not bypass server-side access checks

## Audit requirements

These changes must be auditable:
- account approvals
- account rejections
- role changes
- report state changes
- lecture version uploads
- superseding an active lecture version

## First-admin bootstrap

The first admin account is created operationally outside normal user flows.

Approved bootstrap methods:
- direct database seed in a protected environment
- one-time admin bootstrap script using service credentials

Forbidden bootstrap method:
- auto-promoting the first signed-up user in production
