# P05 Search and Topic Practice
## Dependencies
P03, P04
## Scope
- Implement keyword-only search
- Implement topic and question result cards
- Implement practice-from-topic entry points
- Implement no-results and stale-link behavior

## Explicitly out of scope
- Custom quiz builder internals beyond prefill

## Primary contracts
- 10-functional/15-search-and-custom-quiz.md
- 20-contracts/25-api-contracts-study-search-report.md

## Acceptance criteria
- Keyword search returns lexical matches only
- Topic results deep-link correctly
- Practice-this-topic prefill works
- No-results state is explicit

## Definition of done
- No semantic/vector dependency exists
- Search indexing updates from active content only
