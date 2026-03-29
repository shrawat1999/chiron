# RFUMS Lecture Companion Spec Bundle

This bundle is the source of truth for a fully decision-complete v1 build of the RFUMS lecture companion.

## What this bundle covers

- Product behavior
- User flows and terminal outcomes
- Data contracts
- API contracts
- State machines
- AI prompt templates
- Local WSL CLI workflow
- Import/upload workflow from local CLI to the website
- Role and access control
- Search and custom quiz behavior
- Analytics and reporting
- Implementation package breakdown for Codex

## What this bundle does not do

- It does not provide a finished codebase.
- It does not leave open product decisions for Codex to guess.
- It does not require any user-authored prompts.
- It does not rely on frontend transcript access.
- It does not include video hosting or playback.

## Hard constraints baked into this bundle

- Web app only
- Vercel + Supabase required
- Claude Opus 4.6 is mandatory for document generation
- Other AI steps may switch between GPT-5.4, Claude Opus 4.6, and Gemini 3.1 Pro Preview
- Local lecture processing and approval happen in a Windows + WSL CLI workflow
- Only approved lecture packages are uploaded to the website
- Every lecture requires local audio/video plus at least one PowerPoint or PDF
- Questions are always 5-option single-best-answer MCQs
- Question generation is lecture-bound only
- Search is keyword-only, not semantic
- Users can never generate new AI content from the site
- Users never have to write their own prompts

## Folder map

- `00-foundation/` product principles, glossary, roles
- `10-functional/` end-user and admin behavior
- `20-contracts/` entities, APIs, states, events, RLS, closure matrix
- `30-prompts/` every AI prompt used in v1
- `40-technical/` stack and architecture decisions
- `50-build-plan/` codex-sized implementation packages
- `60-schemas/` structured output and API schemas
- `70-validation/` consistency, acceptance, and line-count checks

## Reading order

1. `00-foundation/01-product-principles.md`
2. `10-functional/`
3. `20-contracts/`
4. `30-prompts/`
5. `40-technical/`
6. `50-build-plan/`
7. `70-validation/`

## Validation standard

This bundle is valid only if all of the following are true:

- No unresolved placeholders remain.
- No file exceeds 500 lines.
- Every mutable action in a flow maps to a named contract and state owner.
- Every AI invocation maps to a named prompt and output schema, or is explicitly marked as non-AI.
- Every user-visible terminal state is defined.
- Every approval, import, and versioning path is closed.

The validation files in `70-validation/` are written to be checked after bundle generation.
