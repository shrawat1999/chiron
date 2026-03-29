# Role and Permission Matrix

## Role definitions

### Admin
Full operational role. Admins can approve queued users, assign roles, resolve reports, view analytics, and import approved lecture packages through the local CLI workflow.

### User
Standard study role. Users can browse published lecture content, search, answer questions, create custom quizzes from approved questions, tag questions, and submit reports.

### Beta user
Standard study role plus access to beta-flagged features and preview deployments if separately provisioned in the preview environment.

### Test user
Standard study role for QA and development validation. May access preview deployments and test-only UI diagnostics. Does not gain content-mutation powers.

## Permission matrix

| Capability | Admin | User | Beta user | Test user |
|---|---|---:|---:|---:|
| Sign in with email/password | Yes | Yes | Yes | Yes |
| Sign in with Google | Yes | Yes | Yes | Yes |
| Auto-approval for RFUMS domains | Yes | Yes | Yes | Yes |
| Manual-approval queue entry for other domains | Yes | Yes | Yes | Yes |
| Access published notes | Yes | Yes | Yes | Yes |
| Access published questions | Yes | Yes | Yes | Yes |
| Search topics/questions | Yes | Yes | Yes | Yes |
| Create custom quizzes from approved pool | Yes | Yes | Yes | Yes |
| Submit question attempt | Yes | Yes | Yes | Yes |
| Tag a question | Yes | Yes | Yes | Yes |
| Submit content report | Yes | Yes | Yes | Yes |
| View own attempt history | Yes | Yes | Yes | Yes |
| View aggregate question analytics | Yes | No | No | No |
| View pending-user queue | Yes | No | No | No |
| Approve or reject queued users | Yes | No | No | No |
| Assign roles | Yes | No | No | No |
| Resolve reports | Yes | No | No | No |
| View content inventory and versions | Yes | No | No | No |
| Upload lecture package | Yes, via local CLI only | No | No | No |
| Generate notes/questions | Yes, via local CLI only | No | No | No |
| Approve lecture package | Yes, via local CLI only | No | No | No |
| Edit content in web app | No | No | No | No |

## Role inheritance rules

- `beta_user` inherits all `user` permissions.
- `test_user` inherits all `user` permissions.
- `admin` does not have a separate study mode; admin can use all user study features.

## Environment rules

### Production environment
- `admin`, `user`, `beta_user`, and `test_user` may sign in if their account approval state is `approved`.
- Preview-specific feature flags must remain hidden from `user`.

### Preview environment
- `admin`, `beta_user`, and `test_user` may be provisioned separately for preview use.
- `user` access to preview is not required in v1.

Preview-environment account provisioning is operational, not part of production user flows.

## Content control rule

Roles do not change content ownership:
- Only admins control lecture content.
- No non-admin role may upload, edit, approve, reject, or regenerate lecture content.
