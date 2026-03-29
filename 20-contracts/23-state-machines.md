# State Machines

## Account approval state machine

States:
- `email_unverified`
- `approved`
- `pending_admin_approval`
- `rejected`

Transitions:
- new email/password signup -> `email_unverified`
- verified approved-domain user -> `approved`
- verified non-approved-domain user -> `pending_admin_approval`
- admin approves pending user -> `approved`
- admin rejects pending user -> `rejected`
- admin may later change `rejected` -> `approved`
- unverified user cannot transition directly to `rejected` without first being verified and queued

Guards:
- only admin may transition pending/rejected users
- route access requires `approved`

## Role state machine

Allowed roles:
- `admin`
- `user`
- `beta_user`
- `test_user`

Transitions:
- default on create -> `user`
- admin may change any role to any other role
- system must block removal of the final remaining admin

## Local lecture processing state machine

States:
- `workspace_created`
- `assets_normalized`
- `transcribed`
- `lecture_map_generated`
- `notes_generated`
- `questions_generated`
- `review_ready`
- `approved_local`
- `rejected_local`
- `uploaded`
- `upload_failed`

Transitions:
- init success -> `workspace_created`
- normalize success -> `assets_normalized`
- transcribe success -> `transcribed`
- lecture-map success -> `lecture_map_generated`
- notes success -> `notes_generated`
- questions success -> `questions_generated`
- validate/review build success -> `review_ready`
- approve -> `approved_local`
- reject -> `rejected_local`
- approved_local + upload success -> `uploaded`
- approved_local + upload failure -> `upload_failed`

Rules:
- local approval can happen only from `review_ready`
- upload can happen only from `approved_local`
- rejection may be followed by regeneration and a new local draft iteration
- local states do not appear in the cloud database

## Lecture version state machine

Cloud states:
- `active_published`
- `superseded`

Transitions:
- first uploaded version -> `active_published`
- new uploaded version for same lecture:
  - new version -> `active_published`
  - previous active version -> `superseded`

Rules:
- exactly one active version per lecture
- superseded versions are immutable and retained

## Import session state machine

States:
- `created`
- `asset_upload_in_progress`
- `assets_uploaded`
- `finalize_requested`
- `committed`
- `failed`

Transitions:
- create session -> `created`
- first asset upload -> `asset_upload_in_progress`
- all required assets uploaded -> `assets_uploaded`
- finalize call received -> `finalize_requested`
- database + storage commit success -> `committed`
- any irrecoverable failure -> `failed`

Rules:
- a committed session cannot be finalized again
- a failed session cannot be reused

## Report state machine

States:
- `open`
- `in_review`
- `resolved`
- `dismissed`

Transitions:
- user submits report -> `open`
- admin triages -> `in_review`
- admin resolves -> `resolved`
- admin dismisses -> `dismissed`

Rules:
- no reopen action exists in the v1 UI
- `resolved` and `dismissed` are terminal in the product

## Custom quiz state machine

States:
- `in_progress`
- `submitted`
- `abandoned`

Transitions:
- quiz creation -> `in_progress`
- user submits -> `submitted`
- 24h inactivity -> `abandoned`

Rules:
- `submitted` is terminal
- `abandoned` is terminal
- only `in_progress` may accept new answers
- an `abandoned` quiz may not be resumed

## Question study tag state model

Possible values:
- `redo`
- `reviewing`
- `relearned`
- `none`

Transitions:
- any value may move to any other value
- setting a value replaces the old one
- absence of row is equivalent to `none`

## Question attempt state model

A question attempt row is immutable and terminal at creation.

Lifecycle:
- question viewed
- answer selected locally
- submission succeeds -> immutable attempt row exists

If submission fails:
- no attempt row is created
- the local UI remains unsaved

## Search result freshness state model

Student-visible search always resolves against current active lecture versions only.

Version change behavior:
- a prior search page may become stale
- clicking stale deep links should degrade gracefully to the current active lecture page with a notice
