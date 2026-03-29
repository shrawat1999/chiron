# Repo Structure

## Preferred monorepo layout

```text
repo/
  apps/
    web/
  packages/
    contracts/
    ui/
    db/
  tools/
    lecturectl/
  supabase/
    migrations/
  specs/
    rfums-lecture-app-spec-bundle/
```

## Directory responsibilities

### `apps/web`
Next.js app:
- auth pages
- browse hierarchy
- lecture notes and questions
- search
- custom quizzes
- admin pages
- app-owned route handlers

### `packages/contracts`
Generated or hand-maintained shared TypeScript types and validators derived from `60-schemas/`.

### `packages/ui`
Shared UI components and app layout primitives.

### `packages/db`
Typed query helpers, SQL wrappers, and shared data-access utilities.

### `tools/lecturectl`
Python local CLI package.

### `supabase/migrations`
Schema, indexes, RLS, triggers, and seed helpers.

### `specs/rfums-lecture-app-spec-bundle`
This bundle.

## Code-size rule

Keep each markdown and code file under 500 lines.
Use folders and nesting for separation instead of oversized files.

## Cross-language boundary

- web app: TypeScript
- local CLI: Python
- shared contract source of truth: JSON schemas + spec markdown
