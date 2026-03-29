# Student Study Workflows

## Preconditions for every study workflow

The user must:
- be authenticated
- have `approval_state = approved`
- have a role in `{user, beta_user, test_user, admin}`

If any precondition fails, the workflow is blocked before content renders.

## Global student navigation

Primary navigation areas:
- hierarchy browser
- search
- custom quizzes
- profile/history

Secondary actions available from study pages:
- report issue
- tag question
- filter to high-yield only

## Flow: browse hierarchy to a lecture

Steps:
1. User opens the app.
2. User chooses a course.
3. User chooses a block.
4. User chooses a week.
5. User chooses a lecture.

Terminal outcomes:
- lecture opened on notes view
- no lectures available in selected hierarchy node
- access revoked between clicks -> redirect to gated page

## Lecture page structure

Every lecture page exposes:
- notes view
- question views for Type A, Type B, Type C
- all-questions view
- high-yield summary at the end of notes
- report issue entry point

The lecture page must not expose:
- transcript
- raw slide deck
- source media player
- generation controls

## Flow: read notes

Steps:
1. User opens lecture notes.
2. Page loads ordered note sections.
3. User may expand inline figures.
4. User may jump to sections using outline navigation.
5. User may click from a note section into a topic-focused practice flow.

Terminal outcomes:
- finished reading
- left page
- clicked a linked practice action
- submitted report from lecture or note section

## Notes rendering rules

- note sections render in lecture order
- high-yield sections may be visually marked
- figures render inline within the owning note section
- callouts render only if present
- no timestamps appear
- no transcript excerpts appear

## Flow: answer a question in lecture-practice mode

Lecture-practice mode means answering a published question directly from the lecture page rather than inside a custom quiz.

Steps:
1. User opens one of the question views.
2. User selects a question card.
3. System starts a question-view timer event.
4. User selects one answer option.
5. User submits the answer.
6. System records a question attempt.
7. System reveals:
   - correctness
   - correct explanation
   - wrong-answer explanations
   - lecturer-stressed mention when required
8. User may change study tag.
9. User may continue to the next question.

Terminal outcomes:
- answer submitted
- page closed before submission
- report submitted
- tag updated

## Lecture-practice rules

- a submission creates a new immutable question attempt record
- users may re-answer the same question multiple times over time
- aggregate class analytics are not shown to users before submission
- v1 does not require showing aggregate class analytics after submission
- the latest personal result may be shown in the lecture question list

## Flow: filter lecture questions

Available filters:
- question type: A, B, C, All
- high-yield only: on/off
- study tag: any, redo, reviewing, relearned, untagged
- answered state: any, answered, unanswered

Terminal outcomes:
- filtered list shown
- no questions match current filters

## Study tag behavior

The study tag is one nullable enum per user per question:
- `redo`
- `reviewing`
- `relearned`
- `none`

Rules:
- setting a new tag replaces the previous tag
- removing a tag sets it back to `none`
- tags are user-private
- tags do not affect the shared question content

## Flow: tag a question

Entry points:
- lecture-practice mode after submission
- question review panel inside a custom quiz
- question details inside search-result-linked views

Steps:
1. User chooses a tag action.
2. System saves the new tag value.
3. System logs a tag-change event.

Terminal outcomes:
- tag set to `redo`
- tag set to `reviewing`
- tag set to `relearned`
- tag cleared to `none`

## Flow: submit a report from a question

Steps:
1. User clicks report on a question.
2. User chooses issue type.
3. User optionally adds comment.
4. System creates a report tied to:
   - target type `question`
   - target id
   - lecture version
   - reporting user
5. Confirmation is shown.

Terminal outcomes:
- report submitted
- duplicate-open-report blocked for same user/target/category
- submission failed

## Flow: submit a report from notes or lecture page

Entry points:
- lecture-level report button
- note-section report button

Target types:
- `lecture`
- `note_section`

Steps mirror question report flow.

## Flow: view personal study history

The profile/history area may show:
- recent custom quizzes
- recent lecture-practice attempts
- current question tags
- counts by tag
- personal correctness history

It may not show:
- mastery scores
- spaced repetition schedule
- class rankings

## Flow: begin a topic-focused practice session from a note section

Steps:
1. User clicks `Practice this topic` from a note section.
2. System opens the custom quiz builder pre-filled with:
   - selected topic key
   - current lecture scope by default
3. User may widen scope before starting.
4. System builds a custom quiz from approved questions only.

Terminal outcomes:
- quiz created
- no matching questions

## Flow: access denied after account state changes

If a user's approval state changes from `approved` to anything else while the user is logged in:
- the next guarded request must redirect to the proper gated page
- protected content must stop rendering
- in-progress custom quizzes may remain stored in the database but are not accessible until the account returns to `approved`
