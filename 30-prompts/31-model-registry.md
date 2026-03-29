# Model Registry

## Purpose

This file defines the only model names and runner policies allowed in v1.

## Document-generation steps

These steps must use Claude Opus 4.6:

- lecture map generation
- note bundle generation
- high-yield summary generation
- question set generation
- repair steps that mutate notes or questions

Allowed Claude execution adapters:
- direct Anthropic API adapter with model id `claude-opus-4-6`
- Claude Code CLI adapter configured to use Opus

Default adapter:
- direct Anthropic API adapter

## Secondary AI steps

These steps may switch between supported models:
- package validation
- consistency review
- non-authoring classification or repair planning

Supported model IDs:
- `gpt-5.4`
- `claude-opus-4-6`
- `gemini-3.1-pro-preview`

Default secondary model:
- `gpt-5.4`

## Runner policy

### Allowed runners
- `anthropic_api`
- `openai_api`
- `google_api`
- `claude_code_cli`
- `codex_cli`

### Runner restrictions
- `codex_cli` may not author the final notes or final questions
- `claude_code_cli` may author notes/questions because the underlying model is Claude
- any step that mutates approved lecture content must preserve its output schema exactly

## Temperature / reasoning guidance

### Claude authored-document steps
- temperature: low or deterministic equivalent
- structured JSON output required
- no freeform markdown output for canonical artifacts

### GPT-5.4 validation steps
- reasoning effort: `medium`
- structured JSON output required

### Gemini 3.1 Pro Preview validation steps
- structured JSON output required
- preview status should be noted in operator logs

## Prompt ownership

Every AI call in v1 must reference one of these prompt files:
- `32-prompt-lecture-map.md`
- `33-prompt-note-bundle.md`
- `34-prompt-question-set.md`
- `35-prompt-package-validator.md`
- `36-prompt-package-repair.md`

No additional AI prompt is allowed unless:
1. a new prompt file is added here
2. a new schema is added to `60-schemas/`
3. the closure matrix is updated
