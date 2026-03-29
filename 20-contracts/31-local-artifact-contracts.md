# Local Artifact Contracts

## Purpose

The local CLI pipeline passes structured artifacts from one step to the next. This file names those artifacts and their schemas so no prompt or command depends on an implicit local file shape.

## Artifact: `lecture-metadata.json`

Source:
- normalized from `lecture.yaml`

Schema:
- `60-schemas/lecture-metadata.schema.json`

Produced by:
- `lecturectl init`

Consumed by:
- all later steps

## Artifact: `slide-text-extracts.json`

Purpose:
- ordered lexical text extracted from merged slide inputs

Schema:
- `60-schemas/slide-text-extracts.schema.json`

Produced by:
- `lecturectl normalize`

Consumed by:
- lecture map prompt
- note bundle prompt
- question set prompt
- validator prompt

## Artifact: `slide-image-inventory.json`

Purpose:
- ordered inventory of extracted candidate figure assets from the slide inputs

Schema:
- `60-schemas/slide-image-inventory.schema.json`

Produced by:
- `lecturectl normalize`

Consumed by:
- lecture map prompt
- note bundle prompt

## Artifact: `transcript-segments.json`

Purpose:
- structured transcript segments with timestamps and low-confidence flags

Schema:
- `60-schemas/transcript-segments.schema.json`

Produced by:
- `lecturectl transcribe`

Consumed by:
- lecture map prompt
- note bundle prompt
- question set prompt
- validator prompt

## Artifact: `deterministic-findings.json`

Purpose:
- non-AI validation findings generated before the AI validator runs

Schema:
- `60-schemas/deterministic-findings.schema.json`

Produced by:
- `lecturectl validate`

Consumed by:
- validator prompt

## Artifact: `lecture-package.json`

Purpose:
- final approved package uploaded to the cloud

Schema:
- `60-schemas/lecture-package.schema.json`

Produced by:
- `lecturectl approve`
- finalized and uploaded by `lecturectl upload`
