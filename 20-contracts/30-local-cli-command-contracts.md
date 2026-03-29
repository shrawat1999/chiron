# Local CLI Command Contracts

## Purpose

This file defines the supported non-interactive command surface of `lecturectl`. Commands must be scriptable and usable from Codex or other local automation.

## Global rules

- every command returns exit code `0` on success and non-zero on failure
- every command writes a structured log entry
- every mutating command updates the local workspace manifest
- commands never upload anything unless the command is explicitly `upload`
- commands must fail if required prior artifacts are missing

## Command: `lecturectl init`

Required inputs:
- `--workspace <path>`
- `lecture.yaml`
- exactly one media file
- at least one slide file

Outputs:
- workspace manifest
- source hash manifest
- normalized directory structure

Success state:
- `workspace_created`

## Command: `lecturectl normalize`

Required prior state:
- `workspace_created`

Outputs:
- extracted audio file
- merged slide pdf
- slide page images
- slide text extract json
- figure inventory json

Success state:
- `assets_normalized`

## Command: `lecturectl transcribe`

Required prior state:
- `assets_normalized`

Required flags:
- `--model large-v3` is fixed in v1

Outputs:
- transcript json
- transcript plain text
- confidence metadata json

Success state:
- `transcribed`

## Command: `lecturectl generate lecture-map`

Required prior state:
- `transcribed`

Outputs:
- `derived/package/lecture-map.json`

Success state:
- `lecture_map_generated`

## Command: `lecturectl generate notes`

Required prior state:
- `lecture_map_generated`

Outputs:
- `derived/package/note-bundle.json`

Success state:
- `notes_generated`

## Command: `lecturectl generate questions`

Required prior state:
- `notes_generated`

Outputs:
- `derived/package/question-set.json`

Success state:
- `questions_generated`

## Command: `lecturectl validate`

Required prior state:
- `questions_generated`

Outputs:
- `derived/package/validation-report.json`
- deterministic validation log
- duplicate detection report if applicable

Success states:
- `review_ready`
- `validation_blocked`

## Command: `lecturectl review build`

Required prior state:
- `review_ready` or `validation_blocked`

Outputs:
- `review/index.html`
- `review/notes.md`
- `review/questions.csv`
- `review/validation-summary.md`
- `review/figures/`

## Command: `lecturectl approve`

Required prior state:
- `review_ready`

Required flags:
- `--notes approved`
- `--questions approved`

Optional flags:
- `--allow-reduced-set-exception` only if validator explicitly recommended it

Outputs:
- `derived/package/approval-manifest.json`

Success state:
- `approved_local`

Failure state:
- `rejected_local`

## Command: `lecturectl regenerate`

Allowed scopes:
- `lecture-map`
- `notes`
- `questions`
- `all`

Behavior:
- increments local draft iteration counter
- preserves prior artifacts in iteration-specific archive folder
- reruns downstream dependent steps

## Command: `lecturectl upload`

Required prior state:
- `approved_local`

Outputs:
- upload receipt json
- committed lecture version id
- version number

Success state:
- `uploaded`

## Command: `lecturectl run all`

Convenience pipeline:
- `init`
- `normalize`
- `transcribe`
- `generate lecture-map`
- `generate notes`
- `generate questions`
- `validate`
- `review build`

It must stop before `approve` and `upload`.

## Runner selection flags

Global AI runner flags:
- `--docgen-runner` in `{anthropic_api, claude_code_cli}`
- `--validation-runner` in `{openai_api, anthropic_api, google_api, claude_code_cli, codex_cli}`
- `--validation-model` in `{gpt-5.4, claude-opus-4-6, gemini-3.1-pro-preview}`

Rules:
- document generation runner may not be `codex_cli`
- document generation model is fixed to Claude Opus 4.6

## Required local artifact filenames

- `workspace/manifest.json`
- `derived/transcript/transcript.json`
- `derived/transcript/transcript.txt`
- `derived/slides/slide-text.json`
- `derived/slides/figure-inventory.json`
- `derived/package/lecture-map.json`
- `derived/package/note-bundle.json`
- `derived/package/question-set.json`
- `derived/package/validation-report.json`
- `derived/package/approval-manifest.json`
- `derived/package/lecture-package.json`

## Exit-code rule

Implementors may use any non-zero values they want, but they must at least distinguish:
- invalid workspace
- missing prerequisite artifact
- AI call failure
- validation blocked
- upload failure
