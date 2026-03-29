# P10 Document Generation and Prompts
## Dependencies
P08, P09
## Scope
- Implement prompt loading
- Implement Claude document-generation steps
- Implement secondary-model validator adapter
- Wire structured outputs to schemas

## Explicitly out of scope
- Local approval and upload

## Primary contracts
- 30-prompts/31-model-registry.md
- 30-prompts/32-prompt-lecture-map.md
- 30-prompts/33-prompt-note-bundle.md
- 30-prompts/34-prompt-question-set.md

## Acceptance criteria
- Lecture map, note bundle, and question set generate schema-valid artifacts
- Claude-only rule enforced for document generation
- Secondary-model switch works for validator steps

## Definition of done
- No user-authored prompts exist anywhere
