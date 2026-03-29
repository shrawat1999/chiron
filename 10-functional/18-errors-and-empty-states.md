# Errors and Empty States

## Auth errors

### Invalid email/password login
Show:
- generic invalid credentials message
- link to forgot password
Do not show:
- whether the email exists

### Email unverified
Show:
- verification required page
- resend verification action
Hide:
- all protected app content

### Pending approval
Show:
- pending approval page
- approved-domain rule summary
- sign-out action
Hide:
- all protected app content

### Rejected
Show:
- rejected page
- support/contact instructions
- sign-out action
Hide:
- all protected app content

## Hierarchy empty states

### No courses available
Show:
- empty browse state
- search shortcut
- sign-out and profile access

### No blocks, weeks, or lectures in selected node
Show:
- empty state for that node
- back navigation
- no content placeholder

## Lecture content errors

### Lecture exists but no active version
Show:
- unavailable lecture state
- admin contact text
Do not:
- surface superseded content to regular users

### Note section anchor missing
If a deep link points to a missing topic section:
- open lecture notes top
- show "section no longer available in current version"

### Question missing after version change
If a deep link points to a missing question:
- open lecture question list
- show "question no longer available in current version"

## Search empty and error states

### Query too short
Show:
- validation message
- do not execute search

### No results
Show:
- no-results state
- current query
- clear filters action

### Search backend failure
Show:
- retry action
- generic temporary error
Do not:
- fabricate or cache stale results as fresh results

## Quiz builder empty states

### No eligible questions
Show:
- no matching questions state
- current filters and scope summary
- actions to widen filters

### Requested count exceeds available
Show:
- quiz created with reduced count
- explicit notice of actual count used

## Quiz attempt states

### In-progress quiz reload within 24 hours
Show:
- resume prompt
- discard and restart option

### Abandoned quiz
Show:
- attempt summary if any answers exist
- restart action
Do not:
- resume abandoned quiz

### Submit failure
If submission fails after one or more item answers were saved:
- keep quiz `in_progress`
- show retry submission state

## Question-answering errors

### Answer submit failure
If a lecture-practice submission fails:
- show retry state
- do not mark the question as answered
- preserve selected option locally if possible

### Tag save failure
Show:
- tag save failed
- restore previous known tag state

## Report errors

### Duplicate open report
If the same user reports the same target with the same issue type while an open report already exists:
- block the new report
- show "report already open"

### Report submission failure
Show:
- retry state
- do not create partial report rows

## Admin queue empty states

### No pending users
Show:
- empty queue state

### No open reports
Show:
- empty reports queue state

### No analytics data yet
Show:
- analytics empty state rather than zeros implying usage

## Import/versioning edge states visible in web app

### Lecture superseded while user is browsing
Behavior:
- current page remains usable for that request
- next fresh content fetch resolves to the newest active version
- quiz snapshots continue using the version they were created from

### Report target on superseded content
Behavior:
- existing reports stay tied to the historical target version
- admins can still view them in report triage
