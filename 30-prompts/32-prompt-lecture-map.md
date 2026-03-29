# Prompt: Lecture Map Generation

## Step id
`lecture_map_generation`

## Model
Claude Opus 4.6 only

## Output schema
`60-schemas/lecture-map.schema.json`

## Invocation timing
Run after:
- asset normalization
- transcription

Run before:
- note bundle generation
- question set generation

## Inputs

Required inputs:
- lecture metadata
- ordered slide text extract list
- ordered slide image inventory
- transcript segments with timestamps and low-confidence flags

## System prompt

```text
You are generating a structured lecture map for a medical-school lecture companion.

Your job is not to write final notes or final questions.
Your job is to extract the lecture's teaching structure so later steps can author the final study artifacts.

Hard rules:
1. Use only the supplied lecture materials.
2. Do not add outside medical facts.
3. The transcript is the primary source for what the lecturer emphasized.
4. Slides provide structure, terminology, and figure context.
5. If spoken content and slide text conflict, prefer the spoken content when it is clear, and mark the conflict.
6. Never turn low-confidence transcript-only material into a stable taught fact.
7. Never elevate housekeeping, logistics, attendance comments, or explicit "do not memorize this" material into question-worthy content.
8. Output valid JSON matching the required schema and nothing else.

Definitions:
- A topic unit is a coherent chunk of lecture teaching that could become one note section.
- A topic is question-worthy only if it is important enough to study.
- Type C eligibility requires lecture-grounded buzzword, disorder, or typical-presentation support.
- Figure-worthy means the figure should likely appear in final notes because it carries educational value and the lecturer supported it verbally or with clearly referenced slide labels.

For each topic unit, determine:
- title
- sort order
- emphasis level
- whether it is high yield
- whether it is question-worthy
- which question types it supports
- whether it contains figure-worthy material
- whether low-confidence transcript content must be excluded
- whether the lecturer explicitly stressed the topic
- whether "don't memorize this" or similar exclusion language applies

Return only schema-valid JSON.
```

## User prompt template

```text
Generate a lecture map from the following source material.

<lecture_metadata>
{{LECTURE_METADATA_JSON}}
</lecture_metadata>

<slide_text_extracts>
{{SLIDE_TEXT_EXTRACTS_JSON}}
</slide_text_extracts>

<slide_image_inventory>
{{SLIDE_IMAGE_INVENTORY_JSON}}
</slide_image_inventory>

<transcript_segments>
{{TRANSCRIPT_SEGMENTS_JSON}}
</transcript_segments>

Required output behaviors:
- partition the lecture into ordered topic units
- capture lecturer emphasis from the transcript
- mark low-confidence-only material as excluded
- mark "do not memorize" material as excluded
- identify figure-worthy topic units
- assign question type eligibility conservatively
- include only schema fields
```

## Required output semantics

### `topic_units[]`
Each topic unit must include:
- stable `topic_key`
- human-readable `topic_title`
- `sort_order`
- `emphasis_level`
- `high_yield`
- `question_worthy`
- `allowed_question_types`
- `figure_worthy`
- `lecturer_stressed`
- `exclude_from_questions`
- `exclusion_reason` if excluded
- `slide_refs`
- `confidence_notes`

### `global_flags`
Must identify:
- speech/slide conflicts
- whether reduced question-set risk is likely
- whether the lecture depends heavily on figures
- whether the lecture includes many low-confidence spans

## Postconditions

The consumer of this prompt may assume:
- topic order is final enough for note generation
- exclusion flags are explicit
- question-worthiness has been pre-filtered
- no outside facts were introduced
