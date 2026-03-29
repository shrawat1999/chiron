# System Architecture

## High-level shape

There are two runtime planes.

### Plane 1: local admin processing plane
Runs inside Windows + WSL on the admin machine.
Responsibilities:
- local source-file handling
- normalization
- transcription
- AI generation
- local validation
- local approval
- upload to cloud

### Plane 2: cloud user-serving plane
Runs on Vercel + Supabase.
Responsibilities:
- authentication
- account approval queue
- content serving
- search
- custom quiz assembly
- attempt capture
- reports
- analytics
- admin dashboards

## Core data boundaries

### Local only by default
- raw source media
- raw source slide files
- raw transcript
- intermediate local draft iterations

### Uploaded to cloud
- approved lecture package
- note figure assets
- approval manifest
- validation summary
- immutable lecture-version records

## Render model

Preferred v1 model:
- server-rendered app shell and content pages via Next.js App Router
- client components only where interactivity is required:
  - answer submission
  - tagging
  - quiz state
  - search UI
  - report modals

## Search architecture

- indexed directly in Postgres from approved content tables
- `tsvector` columns are written or refreshed synchronously during import finalize
- trigram search is used for tolerant matching
- result ranking is done by SQL rules matching the functional spec
- no background embedding or semantic index job exists in v1

## Analytics architecture

- immutable attempt and event rows are the source of truth
- admin dashboards read from SQL views or direct aggregate queries over those rows
- no third-party analytics dependency is required for v1 product behavior
- no scheduled aggregation job is required in v1

## Import architecture

1. CLI requests import session from Vercel route handler.
2. Server returns signed Supabase Storage upload URLs.
3. CLI uploads approved assets directly to Storage.
4. CLI finalizes import via Vercel route handler.
5. Server validates assets and writes lecture-version transaction.
6. Prior active version is superseded.

## Failure isolation

- local generation failures do not affect the cloud app
- cloud import failures do not mutate current active lecture versions
- version activation happens only after successful finalize commit

## Privacy architecture

- all lecture-derived assets stay behind authenticated approved access
- no public transcript or source-file exposure
- note figures use private storage access paths
