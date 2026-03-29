# Admin Local CLI Workflow

## Purpose

The local CLI is the only supported workflow for lecture generation, review, approval, regeneration, and upload. The web app never generates or approves lecture content.

## Target operator environment

Primary target:
- Windows host with WSL2
- Ubuntu inside WSL
- local lecture files stored in WSL-accessible directories

Required local tools:
- Python 3.12
- `uv`
- Node.js 22 LTS
- `pnpm`
- `ffmpeg`
- `libreoffice` headless
- `poppler-utils`
- `tesseract` is not required
- `faster-whisper` with `large-v3`
- `python-pptx`
- `PyMuPDF`

Optional local tools:
- Claude Code CLI
- Codex CLI

## Supported source inputs

Exactly one local media input:
- one video file, or
- one audio-only file

One or more slide inputs:
- `.pptx`
- `.pdf`

Rules:
- at least one slide file is mandatory
- if more than one slide file is supplied, they are merged into one lecture source sequence in the exact admin-provided order
- login and download from the lecture site are manual and out of scope

## Local workspace layout

Every lecture workspace uses this structure:

- `workspace/lecture.yaml`
- `workspace/input/media/*`
- `workspace/input/slides/*`
- `workspace/derived/audio/`
- `workspace/derived/slides/`
- `workspace/derived/transcript/`
- `workspace/derived/package/`
- `workspace/review/`
- `workspace/logs/`

## Required `lecture.yaml`

The metadata file must include:
- `course_slug`
- `course_title`
- `block_slug`
- `block_title`
- `week_slug`
- `week_title`
- `lecture_slug`
- `lecture_title`
- `lecture_date`
- `lecturer_display_name`
- `lecture_sort_order`
- `slide_file_order[]`
- `media_filename`
- `language = en`
- `operator_name`
- `source_local_timezone`

## CLI stages

### Stage 1: workspace initialization
Command class:
- `lecturectl init`

Behavior:
- validates required metadata keys
- validates presence of one media file and one or more slide files
- computes source hashes
- assigns local workspace id
- writes normalized manifest shell

Terminal outcomes:
- `workspace_created`
- `workspace_invalid`

### Stage 2: asset normalization
Command class:
- `lecturectl normalize`

Behavior:
- extracts audio from video if needed
- converts PowerPoint files to PDF
- merges slide PDFs in declared order
- renders page previews
- extracts slide text and labeled text where possible
- extracts candidate figure images from slides
- records slide ordering and page ids

Terminal outcomes:
- `assets_normalized`
- `normalization_failed`

### Stage 3: transcription
Command class:
- `lecturectl transcribe`

Fixed model:
- Whisper `large-v3`

Behavior:
- runs transcription locally
- emits timestamped segments
- computes low-confidence flags
- stores transcript json and plain text
- stores segment-level timing metadata for internal use only

Low-confidence rule:
- a segment is marked low-confidence if transcription confidence falls below the configured threshold or if the segment is otherwise flagged unstable by the transcription adapter

Terminal outcomes:
- `transcribed`
- `transcription_failed`

### Stage 4: lecture map generation
Command class:
- `lecturectl generate lecture-map`

AI requirement:
- document-generation runner must be Claude
- allowed implementations:
  - Anthropic API adapter
  - Claude Code CLI adapter

Behavior:
- creates structured topic map
- identifies emphasis signals
- marks question-worthy topics
- marks figure-worthy sections
- marks low-confidence exclusions

Terminal outcomes:
- `lecture_map_generated`
- `lecture_map_failed`

### Stage 5: note bundle generation
Command class:
- `lecturectl generate notes`

AI requirement:
- Claude only

Behavior:
- generates structured note sections
- generates callouts
- chooses figure placements
- writes high-yield summary
- writes search excerpts

Terminal outcomes:
- `notes_generated`
- `notes_generation_failed`

### Stage 6: question set generation
Command class:
- `lecturectl generate questions`

AI requirement:
- Claude only

Behavior:
- generates Type A, B, and C questions
- allocates question count based on topic importance rules
- enforces 5-option single-best-answer format
- writes explanations and wrong-option explanations
- flags high-yield questions

Terminal outcomes:
- `questions_generated`
- `questions_generation_failed`

### Stage 7: validation
Command class:
- `lecturectl validate`

Behavior:
- runs schema validation
- runs deterministic rule checks
- runs AI validator prompt
- checks for duplicate questions
- checks lecture-boundedness
- checks prohibited content
- checks minimum question floors or explicit reduced-set exception

Allowed validator models:
- GPT-5.4
- Claude Opus 4.6
- Gemini 3.1 Pro Preview

Default validator model:
- GPT-5.4

Terminal outcomes:
- `review_ready`
- `validation_blocked`

### Stage 8: local review artifact build
Command class:
- `lecturectl review build`

Behavior:
- writes human-readable HTML review
- writes notes markdown review
- writes question review table
- writes validation summary
- writes figure gallery
- highlights blocked issues and warnings
- exposes low-confidence exclusions for admin review

Terminal outcomes:
- `review_ready`
- `review_build_failed`

### Stage 9: local approval
Command class:
- `lecturectl approve`

Behavior:
- allows approval only at package level
- notes bundle approval is whole-bundle only
- question set approval is whole-set only
- no question-by-question approval exists in v1
- writes approval manifest with operator, timestamp, hashes, and decision

Approval requirements:
- notes bundle approved
- question set approved
- no blocking validation issues unless operator explicitly used the allowed reduced-set override flow

Terminal outcomes:
- `approved_local`
- `rejected_local`

### Stage 10: upload
Command class:
- `lecturectl upload`

Behavior:
- creates import session against the website
- uploads approved assets and package files
- finalizes lecture version creation
- marks any previous active lecture version as `superseded`

Terminal outcomes:
- `uploaded`
- `upload_failed`

## Regeneration workflow

Admins may regenerate only locally.

Supported regeneration scopes:
- lecture map only
- notes only
- questions only
- full package

Rules:
- regeneration creates a new local draft iteration
- local draft iterations are not visible on the website
- only an approved upload creates a new cloud lecture version
- cloud versions are immutable after upload

## Reduced question-set exception

Default expectation:
- every lecture package includes all three types

Default floors before exception:
- Type A: at least 6
- Type B: at least 4
- Type C: at least 2

If the validator reports `insufficient_source_material_for_floor`, the admin has only two legal options:
- regenerate and try again, or
- approve with explicit reduced-set exception

The reduced-set exception must:
- be recorded in the approval manifest
- include validator evidence
- preserve all three question types if at all possible

## Codex CLI and Claude Code CLI usage

Supported local runner adapters:
- direct API adapters
- Claude Code CLI adapter
- Codex CLI adapter for non-document-generation steps

Hard rule:
- the authored notes and question content must come from Claude, not Codex

Allowed CLI role split:
- Claude Code CLI may run lecture-map, notes, and question generation
- Codex CLI may run contract checks, repair suggestions, packaging checks, and consistency validation
- direct provider APIs may replace either CLI adapter without changing product behavior

## Upload boundary

Only approved output goes to the website.

Uploaded by default:
- lecture metadata
- note bundle
- high-yield summary
- question set
- note figure assets
- approval manifest
- source hashes
- validation summary

Not uploaded by default:
- raw transcript
- raw source media
- raw slide decks

## Local review terminal outcomes

The admin local review flow ends in exactly one of these:
- approve and upload
- approve and upload later
- reject and regenerate
- reject and abandon
