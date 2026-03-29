# Auth and Access

## Allowed authentication methods

Only these methods are allowed in v1:

- email + password
- Google OAuth

Not allowed:
- magic link only flows
- phone auth
- anonymous auth
- GitHub, Microsoft, Apple, or other providers
- SSO

## Approval rule

After the user's email is verified, access is decided by verified email domain.

### Auto-approved domains

A verified email is auto-approved if its domain is:

- exactly `rfums.org`
- exactly `my.rfums.org`
- or a subdomain with a dot boundary ending in either of those values

Examples that must auto-approve:
- `student@rfums.org`
- `student@my.rfums.org`
- `student@dept.rfums.org`
- `student@x.my.rfums.org`

Examples that must not auto-approve:
- `student@rfums.org.evil.com`
- `student@myrfums.org`
- `student@rfums-edu.org`

## Account approval state machine

States:
- `email_unverified`
- `approved`
- `pending_admin_approval`
- `rejected`

Rules:
- A newly created email/password account starts as `email_unverified`.
- A newly created Google account is treated as verified if Google returns a verified email.
- No authenticated user may access the app shell until `approval_state = approved`.
- A non-auto-approved verified user must enter `pending_admin_approval`.
- A rejected user stays blocked until an admin later changes the state to `approved`.

## Core route groups

### Public routes
Accessible without authentication:
- landing page
- sign up
- log in
- forgot password
- reset password
- email verification completion page

### Pending-state routes
Accessible to authenticated users whose account is not yet usable:
- pending approval page
- rejected page
- email verification required page
- sign out

### Approved app routes
Accessible only to `approved` users:
- lecture browsing
- lecture notes
- lecture questions
- search
- custom quizzes
- reports
- profile

### Admin routes
Accessible only to `approved` users with role `admin`:
- pending user queue
- role assignment
- report triage
- analytics
- content inventory

## Flow: sign up with email + password

Preconditions:
- user is not signed in
- email address is not already attached to an existing account

Steps:
1. User enters email and password.
2. System validates password policy.
3. System creates auth account.
4. System sends verification email.
5. System creates or upserts local profile row with:
   - email
   - auth_provider = `email_password`
   - approval_state = `email_unverified`
6. User is shown a verification-required screen.

Terminal outcomes:
- `email_unverified`: success, but no site access yet
- validation error: account not created
- duplicate account: user is redirected to log in
- delivery failure: account exists but user remains unverified until they successfully resend or verify

## Flow: verify email for email + password sign-up

Preconditions:
- account exists
- user clicked a valid verification link

Steps:
1. Verification callback completes Supabase verification.
2. App finalizes session and syncs local profile.
3. App reads verified email domain.
4. If domain auto-approves, set `approval_state = approved`.
5. Otherwise set `approval_state = pending_admin_approval` and create a queue item.

Terminal outcomes:
- auto-approved: user enters app immediately
- queued: user is redirected to pending approval page
- verification failure: user remains `email_unverified`

## Flow: sign up or sign in with Google

Preconditions:
- user chooses Google sign-in
- Google OAuth succeeds

Steps:
1. OAuth callback returns authenticated session.
2. App finalizes session and syncs local profile.
3. If Google returns unverified email, set `approval_state = email_unverified` and block app access.
4. If verified and domain auto-approves, set `approval_state = approved`.
5. If verified but domain does not auto-approve, set `approval_state = pending_admin_approval` and create a queue item.

Terminal outcomes:
- auto-approved: user enters app immediately
- queued: user lands on pending approval page
- unverified Google email: blocked on verification-required page
- OAuth failure: no session

## Flow: log in with email + password

Preconditions:
- user has an existing account

Steps:
1. User submits email and password.
2. Supabase authenticates.
3. App finalizes session and syncs profile.
4. App gates by approval state and role.

Terminal outcomes:
- `approved`: redirect to the last requested app route or app home
- `email_unverified`: redirect to email verification required page
- `pending_admin_approval`: redirect to pending approval page
- `rejected`: redirect to rejected page
- invalid credentials: stay on login page with error

## Flow: forgot password

Preconditions:
- account exists for the submitted email

Steps:
1. User submits email on forgot-password page.
2. System sends reset email through Supabase.
3. User follows reset link.
4. User sets a new password.
5. User is redirected to login.

Terminal outcomes:
- reset initiated
- invalid or expired reset link
- reset completed

## Flow: pending approval queue entry

A queue entry must exist only when all are true:
- user is authenticated
- email is verified
- domain is not auto-approved
- approval state is `pending_admin_approval`

The queue entry stores:
- profile id
- email
- domain
- auth provider
- first requested at
- current state
- admin decision metadata once resolved

## Flow: admin approves queued user

Preconditions:
- actor is admin
- target user state is `pending_admin_approval`

Steps:
1. Admin opens pending user queue.
2. Admin selects user.
3. Admin approves.
4. System sets `approval_state = approved`.
5. System records decision metadata.
6. User may enter the site on their next request or immediately if currently signed in and refreshed.

Terminal outcomes:
- approved
- target no longer pending
- admin action denied if actor is not admin

## Flow: admin rejects queued user

Preconditions:
- actor is admin
- target user state is `pending_admin_approval`

Steps:
1. Admin opens pending queue.
2. Admin rejects user.
3. System sets `approval_state = rejected`.
4. System records decision metadata.

Terminal outcomes:
- rejected
- target no longer pending

## Flow: rejected user access

If a rejected user signs in:
- authentication succeeds
- route guard redirects to rejected page
- no app content may be viewed
- allowed actions are sign out and support/contact instructions only

## Role assignment rules

- Every newly created approved account defaults to role `user`.
- Only admins may assign roles `admin`, `beta_user`, or `test_user`.
- Role assignment is separate from approval state.
- Auto-approval never grants admin privileges.

## Forbidden self-service actions in v1

Users cannot:
- change their own role
- approve themselves
- bypass approval by deep-linking to app routes
- self-change their email inside the product
- delete their own account inside the product

## Session and route guard rules

- Middleware or server-side route guards must check both authentication and local approval state.
- Approved app routes require `approved`.
- Admin routes require `approved` plus role `admin`.
- Pending-state pages must be reachable even when app routes are blocked.
- The app must never partially render protected lecture content before redirecting.

## User-visible terminal pages

- verification required
- pending approval
- rejected
- login success -> app
- login failure
- password reset requested
- password reset completed
