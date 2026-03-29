# P14 Hardening and Release
## Dependencies
all previous
## Scope
- Consistency tests
- Spec-to-code coverage checks
- Line-count and schema validation
- Preview/prod config hardening
- Operational docs

## Explicitly out of scope
- New features

## Primary contracts
- 70-validation/71-acceptance-matrix.md
- 70-validation/72-consistency-report.md
- 70-validation/74-bundle-validation.py

## Acceptance criteria
- All package acceptance criteria still pass together
- Protected routes fail closed
- Import and content reads are production-safe

## Definition of done
- Release checklist complete
- No unresolved spec deviations remain
