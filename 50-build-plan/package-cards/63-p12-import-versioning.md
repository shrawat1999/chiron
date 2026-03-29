# P12 Import and Versioning
## Dependencies
P03, P07, P08, P10, P11
## Scope
- Import session endpoints
- Signed storage uploads
- Finalize transaction
- Lecture version superseding
- Content inventory updates

## Explicitly out of scope
- Local generation logic itself

## Primary contracts
- 20-contracts/26-api-contracts-import.md
- 20-contracts/21-content-data-contracts.md
- 20-contracts/23-state-machines.md

## Acceptance criteria
- Approved package uploads create active versions
- Prior versions supersede atomically
- Duplicate-package conflicts are handled

## Definition of done
- Student site reads new versions immediately after commit
