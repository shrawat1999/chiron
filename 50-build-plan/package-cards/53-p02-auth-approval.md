# P02 Auth and Approval
## Dependencies
P01
## Scope
- Implement email/password and Google auth flows
- Implement finalize-session sync
- Implement approval-state gating and pending queue
- Implement admin approve/reject and role assignment

## Explicitly out of scope
- Lecture content pages
- Local CLI import

## Primary contracts
- 10-functional/11-auth-and-access.md
- 20-contracts/24-api-contracts-auth-admin.md
- 20-contracts/29-security-and-rls-contracts.md

## Acceptance criteria
- Approved RFUMS-domain users enter app after verification
- Other verified users go to pending queue
- Rejected users are blocked
- Admin can approve/reject and change roles

## Definition of done
- Protected routes fail closed
- Last-admin removal blocked
- All auth terminal pages exist
