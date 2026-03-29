# Stack Decisions

## Mandatory platform choices

### Frontend + hosting
- Next.js App Router
- TypeScript
- Vercel deployment

### Backend data/auth/storage
- Supabase Auth
- Supabase Postgres
- Supabase Storage

### Local lecture-processing CLI
- Python 3.12
- `uv`
- Typer for CLI
- `faster-whisper` for transcription
- `ffmpeg` for media extraction
- `python-pptx` + `libreoffice` + `PyMuPDF` for slide normalization

## Search stack

Use PostgreSQL lexical search:
- `tsvector` indexes
- `pg_trgm` extension for typo tolerance

Do not use:
- embeddings
- vector database
- semantic reranking

## Web UI stack

- Tailwind CSS
- shadcn/ui style component layer
- React Server Components where useful
- Route Handlers for app-owned APIs

## Database access

- Supabase JS client for browser and server usage
- server-side writes through trusted server code only
- RLS enabled on application tables

## AI provider stack

### Required authored-document model
- Claude Opus 4.6

### Switchable secondary AI models
- GPT-5.4
- Claude Opus 4.6
- Gemini 3.1 Pro Preview

### Adapter approach
Implement a small internal provider adapter layer instead of hard-coding prompts into any single SDK surface.

## Why this stack

- Vercel + Next.js gives a simple web deployment path
- Supabase covers auth, database, and private asset storage in one system
- Python is the best fit for local transcription and file normalization
- Postgres lexical search satisfies the explicit non-semantic requirement
- Claude satisfies the fixed document-generation requirement

## Explicit non-choices

- no React Native
- no native mobile app
- no vector database
- no separate queue system required in v1
- no separate object store beyond Supabase Storage
- no server-side transcript streaming feature
