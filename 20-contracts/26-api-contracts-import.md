# API Contracts: Import and Upload

## Purpose

These endpoints are used only by the local admin CLI to upload an approved lecture package to the website.

## Auth model

The local CLI uses a machine-level shared secret.

Required header on all import endpoints:
- `X-Import-Key: <shared secret>`

Optional additional headers:
- `X-Operator-Email`
- `X-Request-Id`

The shared secret must not be exposed to normal browser clients.

## Endpoint: `POST /api/import-sessions`

Purpose:
- create an upload session for one approved lecture package

Request body:
```json
{
  "lecture_identity": {
    "course_slug": "renal",
    "course_title": "Renal",
    "block_slug": "kidney",
    "block_title": "Kidney",
    "week_slug": "week-2",
    "week_title": "Week 2",
    "lecture_slug": "glomerular-disease",
    "lecture_title": "Glomerular Disease",
    "lecture_date": "2026-03-20",
    "lecturer_display_name": "Dr. Example",
    "lecture_sort_order": 3
  },
  "package_manifest": {
    "package_hash": "sha256",
    "notes_hash": "sha256",
    "question_set_hash": "sha256",
    "approval_manifest_hash": "sha256",
    "figure_asset_count": 12
  }
}
```

Response 201:
```json
{
  "import_session_id": "uuid",
  "status": "created",
  "asset_uploads": [
    {
      "asset_kind": "lecture_package_json",
      "storage_path": "imports/uuid/lecture-package.json",
      "upload_url": "signed-url"
    },
    {
      "asset_kind": "note_figures_zip",
      "storage_path": "imports/uuid/note-figures.zip",
      "upload_url": "signed-url"
    },
    {
      "asset_kind": "note_bundle_json",
      "storage_path": "imports/uuid/note-bundle.json",
      "upload_url": "signed-url"
    },
    {
      "asset_kind": "question_set_json",
      "storage_path": "imports/uuid/question-set.json",
      "upload_url": "signed-url"
    },
    {
      "asset_kind": "approval_manifest_json",
      "storage_path": "imports/uuid/approval-manifest.json",
      "upload_url": "signed-url"
    },
    {
      "asset_kind": "validation_summary_json",
      "storage_path": "imports/uuid/validation-summary.json",
      "upload_url": "signed-url"
    }
  ]
}
```

Rules:
- session creation must upsert hierarchy nodes if they do not exist
- if an existing node with same slug conflicts on display title, return `409`

## Endpoint: signed asset uploads

The CLI uses the returned signed upload URLs to PUT each required asset.

Required assets:
- lecture package json
- note bundle json
- question set json
- approval manifest json
- validation summary json
- note figures zip if figures exist

Optional assets:
- no optional assets in v1 import contract

## Endpoint: `POST /api/import-sessions/{importSessionId}/finalize`

Purpose:
- verify uploaded assets and commit the new lecture version

Request body:
```json
{
  "uploaded_assets": [
    {
      "asset_kind": "lecture_package_json",
      "storage_path": "imports/uuid/lecture-package.json",
      "sha256": "sha256",
      "byte_size": 12345
    }
  ],
  "lecture_package_json": {
    "see_schema": "60-schemas/lecture-package.schema.json"
  }
}
```

Behavior:
- verify session exists and is not committed
- verify required assets exist in storage
- verify hashes
- validate lecture package schema
- create or locate course/block/week/lecture rows
- create new lecture version
- insert note sections, callouts, figures, summary items, questions, options
- supersede prior active version if any
- commit transaction

Response 201:
```json
{
  "import_session_id": "uuid",
  "lecture_id": "uuid",
  "lecture_version_id": "uuid",
  "version_number": 2,
  "status": "committed"
}
```

Failure responses:
- `400` schema invalid
- `409` session already committed
- `409` asset mismatch
- `422` approval manifest invalid
- `500` commit failure

## Approval-manifest validation rules

Finalize must reject the package unless the approval manifest confirms:
- notes status approved
- question set status approved
- package hash matches uploaded package
- blocking validator issues are absent or an explicit allowed reduced-set exception is recorded

## Import idempotency rules

- a repeated finalize call with the same committed session id returns `409`
- a new session may upload the same lecture content and create a new version only if its package hash differs or the operator intentionally requests a new version with different content
- identical duplicate uploads should be rejected by hash comparison with `409 duplicate_package`

## Visibility rule after commit

After finalize succeeds:
- the new lecture version becomes `active_published`
- the prior active lecture version becomes `superseded`
- search must resolve against the new version
- existing historical attempts remain attached to their historical version rows

## CLI contract after finalize

The CLI must treat the import as successful only after receiving:
- `lecture_version_id`
- `version_number`
- `status = committed`
