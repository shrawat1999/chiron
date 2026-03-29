# Admin Web Workflows

## Scope of admin web app

The admin web app exists for operational control after content is published.

Admin web scope:
- pending user approval
- user role assignment
- report triage
- analytics dashboards
- read-only content inventory and version visibility

Admin web is not used for:
- lecture generation
- lecture approval
- content editing
- question-by-question content review
- transcript review

## Flow: view pending user queue

Preconditions:
- actor role is `admin`
- actor approval state is `approved`

Steps:
1. Admin opens pending user queue.
2. System lists all users with `approval_state = pending_admin_approval`.
3. Admin may sort and filter by:
   - request time
   - email domain
   - auth provider
   - current role

Terminal outcomes:
- queue loaded
- queue empty
- access denied

## Flow: approve pending user

Steps:
1. Admin selects a pending user.
2. Admin clicks approve.
3. System updates:
   - `approval_state = approved`
   - decision metadata
   - queue entry resolved state
4. System returns updated row.

Terminal outcomes:
- approved
- target missing
- target already resolved

## Flow: reject pending user

Steps mirror approve but set:
- `approval_state = rejected`

Terminal outcomes:
- rejected
- target missing
- target already resolved

## Flow: change a user's role

Preconditions:
- actor is admin
- target account is approved or pending; role assignment does not itself grant content access without approval

Allowed target roles:
- `user`
- `beta_user`
- `test_user`
- `admin`

Rules:
- first-admin bootstrap is operational and outside normal UI flow
- there must always remain at least one active admin account
- removing the last admin role is forbidden

Terminal outcomes:
- role changed
- no-op because role unchanged
- forbidden because target would remove last admin
- access denied

## Flow: view content inventory

Content inventory is read-only in v1.

Admin may view:
- courses, blocks, weeks, lectures
- active lecture version metadata
- superseded lecture version metadata
- upload timestamps
- approval manifest summary
- validator summary
- question counts by type
- report counts

Admin may not from the web:
- edit content
- publish unpublished local drafts
- regenerate content
- upload content

## Flow: view lecture version details

A lecture version detail page may show:
- lecture metadata
- version status
- source hashes
- notes summary counts
- question counts
- validation summary
- import metadata

It may not show:
- raw transcript
- raw slide files
- source media player

## Flow: triage content reports

Preconditions:
- actor is admin

Available report states:
- `open`
- `in_review`
- `resolved`
- `dismissed`

Steps:
1. Admin opens report queue.
2. Admin filters by target type, issue type, or state.
3. Admin opens report details.
4. Admin changes state and optionally enters an internal resolution note.

Terminal outcomes:
- state changed
- report missing
- no-op if same state reapplied

Rules:
- resolving a report does not edit content in the web app
- if content changes are needed, admin must handle them through a future local regeneration and upload

## Flow: view analytics dashboard

Admin analytics pages may include:
- question-level aggregates
- lecture-level aggregates
- search usage aggregates
- custom quiz usage aggregates
- report volume

Admin analytics pages may not include:
- raw transcript analytics
- personally identifying leaderboard rankings for students

## Question analytics required metrics

Per question, admins may view:
- total attempts
- unique users attempted
- first-attempt percent correct
- all-attempt percent correct
- median answer time
- option pick distribution
- open report count
- tag distribution
- latest attempt timestamp
- lecture version id

## Lecture analytics required metrics

Per lecture version, admins may view:
- total note section views
- total question attempts
- question attempts by type
- custom quiz inclusion count
- search result click-through count
- report count

## Flow: admin sign-in access loss

If an admin loses approval or role while signed in:
- the next admin route request must fail closed
- admin pages must stop rendering
- the user must be redirected to either the normal approved app shell or the appropriate gated state page
