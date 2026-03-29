# Local CLI Architecture

## Primary design rule

The local CLI is the first-class operator interface. Even when external CLIs are used, the product-facing workflow is still `lecturectl`.

## CLI implementation

Preferred v1 implementation:
- Python package at `tools/lecturectl`
- Typer commands
- JSON files as canonical artifacts
- local file-system workspace per lecture

## Internal adapters

### Media adapter
Responsibilities:
- audio extraction from video
- duration calculation
- media format checks

### Slide adapter
Responsibilities:
- PowerPoint to PDF conversion
- merged slide ordering
- page image rendering
- slide text extraction
- figure extraction

### Transcript adapter
Responsibilities:
- Whisper large-v3 execution
- segment formatting
- low-confidence flags

### AI adapter
Responsibilities:
- prompt loading
- model selection by step id
- structured output parsing
- retry policy

Supported AI adapter backends:
- Anthropic API
- OpenAI API
- Google Gemini API
- Claude Code CLI
- Codex CLI

### Review artifact adapter
Responsibilities:
- HTML review build
- Markdown export
- CSV question review export

### Import adapter
Responsibilities:
- import session creation
- asset upload
- finalize call

## Artifact strategy

Each stage writes its own artifact:
- `lecture-map.json`
- `note-bundle.json`
- `question-set.json`
- `validation-report.json`
- `approval-manifest.json`
- `lecture-package.json`

No stage should rely only on in-memory outputs from a previous stage.

## Deterministic local checks

Before any AI validator runs, the CLI must perform deterministic checks for:
- missing required files
- schema validity
- question count > 50
- non-5-option questions
- missing explanations
- missing topic keys
- missing figure assets
- missing approval status

## Retry rules

- normalization may be retried
- transcription may be retried
- AI generation may be retried
- validation may be retried
- upload may be retried with a new import session

A retry must never silently overwrite the prior artifact without updating local iteration metadata.

## Logging rules

Every CLI run must write:
- step id
- started_at
- finished_at
- runner used
- model used when applicable
- status
- artifact paths
- error summary if failed

## WSL path rule

All workspace paths must be WSL-native paths. Windows paths may be accepted as inputs only if normalized before work begins.
