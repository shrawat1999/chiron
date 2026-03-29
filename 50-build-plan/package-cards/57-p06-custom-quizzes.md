# P06 Custom Quizzes
## Dependencies
P04, P05
## Scope
- Implement quiz builder
- Implement quiz snapshot creation
- Implement quiz answering, autosave, submit, abandon
- Implement filters including high-yield only

## Explicitly out of scope
- On-demand AI generation

## Primary contracts
- 10-functional/15-search-and-custom-quiz.md
- 20-contracts/22-user-and-admin-data-contracts.md
- 20-contracts/25-api-contracts-study-search-report.md

## Acceptance criteria
- Quiz can be created from hierarchy or search scope
- Quiz uses approved questions only
- Resume works before 24h abandonment
- Submitted quizzes are immutable

## Definition of done
- Abandoned quizzes cannot resume
- Requested count gracefully reduces to available count
