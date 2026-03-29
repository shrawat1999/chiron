# P01 Foundations and DB
## Dependencies
none
## Scope
- Create Supabase schema for hierarchy, content, user-state, reports, analytics events, and import sessions
- Enable required extensions and indexes
- Set up RLS skeleton and seed/bootstrapping helpers
- Generate shared JSON-schema-derived TypeScript types if desired

## Explicitly out of scope
- Auth screens
- Search UI
- Local CLI

## Primary contracts
- 20-contracts/21-content-data-contracts.md
- 20-contracts/22-user-and-admin-data-contracts.md
- 20-contracts/23-state-machines.md
- 20-contracts/29-security-and-rls-contracts.md

## Acceptance criteria
- All required tables exist
- All required enums and constraints exist
- RLS is enabled
- At least one bootstrap path exists for first admin
- No file over 500 lines

## Definition of done
- Migrations apply cleanly to empty DB
- Rollback strategy documented
- Type generation or schema validation integrated
