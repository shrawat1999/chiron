# Glossary

## Account approval state
The access state that determines whether an authenticated user may enter the site.

Allowed values:
- `email_unverified`
- `approved`
- `pending_admin_approval`
- `rejected`

## Approval manifest
A local JSON artifact written by the CLI after an admin approves a notes bundle and question set for upload.

## Callout
A short labeled note attached to a note section. In v1 only the allowed callout types may be used.

Allowed types:
- `lecturer_stressed`
- `key_distinction`
- `clinical_correlate`
- `figure_takeaway`
- `mnemonic_from_lecturer`

## Custom quiz
A saved snapshot of existing approved questions assembled from the approved question pool. It never generates new questions.

## Figure asset
An extracted image asset from a slide file that is shown inline in notes.

## High-yield summary
A short end-of-lecture summary containing only the most important approved takeaways from that lecture version.

## Lecture
The leaf node in the hierarchy `course -> block -> week -> lecture`.

## Lecture package
The approved import unit uploaded from the local CLI to the website. It contains lecture metadata, note bundle, question set, summary, figures, and approval metadata.

## Lecture version
A published immutable version of a lecture package stored in the cloud. Only one version per lecture may be active at a time.

## Note bundle
The full structured notes artifact for one lecture version.

## Note section
A topic-level segment of the note bundle. Topic-level search results resolve to note sections.

## Pending approval queue
The admin-facing queue of authenticated users whose verified email domains are not auto-approved.

## Question attempt
A single submitted answer for one question by one user in either lecture-practice mode or custom-quiz mode.

## Question pool
The set of approved published questions currently available for filtering into lecture practice screens and custom quizzes.

## Searchable topic unit
The combination of one note section plus its linked question references and search index fields.

## Student website
The Vercel-hosted application used by approved users to browse lectures, read notes, answer questions, and create custom quizzes.

## Study tag
A user-owned per-question state value used to mark future review intent.

Allowed values:
- `redo`
- `reviewing`
- `relearned`
- `none`

Only one study tag may be active per user per question.

## Superseded version
A formerly active lecture version that has been replaced by a newer uploaded version. Superseded versions remain available to admin analytics and historical attempt references but are hidden from normal student browsing.

## Type A question
A first-order lecture fact question.

## Type B question
A second/third-order mechanism or application question grounded in lecture facts.

## Type C question
A buzzword or typical-presentation NBME-style vignette grounded in lecture material.

## Upload session
A temporary server-side import session created by the local CLI to upload an approved lecture package into cloud storage and database records.
