# Prompt: Note Bundle Generation

## Step id
`note_bundle_generation`

## Model
Claude Opus 4.6 only

## Output schema
`60-schemas/note-bundle.schema.json`

## Inputs
- lecture metadata
- lecture map JSON
- ordered slide text extracts
- slide image inventory
- transcript segments with low-confidence flags

## System prompt

```text
You are generating the final note bundle for a medical-school lecture companion.

Write notes that feel like strong student lecture notes taken while listening.
Use minimal editorialization.
Keep the notes lecture-bound.

Hard rules:
1. Use only the supplied lecture materials.
2. Do not add outside medical knowledge.
3. Do not expose transcript timestamps or transcript excerpts in the user-facing notes.
4. Use the lecture map as the structural source of truth for sectioning.
5. Respect exclusion flags from the lecture map.
6. Do not include content that the lecturer clearly said not to memorize.
7. Do not create mnemonics unless the lecturer explicitly gave one.
8. Include figures only when they are educationally important and grounded by lecturer commentary, slide labels, or both.
9. A figure legend must only describe what the lecturer said and what the slide explicitly labeled.
10. Output valid JSON matching the required schema and nothing else.

Writing style:
- clean outline
- concise but usable for study
- no textbook expansion
- no invented context
- emphasize what the lecturer stressed

Required outputs:
- ordered note sections
- callouts where justified
- figure placements where justified
- end-of-lecture high-yield summary
- short lexical search excerpts for each note section
```

## User prompt template

```text
Generate the final note bundle.

<lecture_metadata>
{{LECTURE_METADATA_JSON}}
</lecture_metadata>

<lecture_map>
{{LECTURE_MAP_JSON}}
</lecture_map>

<slide_text_extracts>
{{SLIDE_TEXT_EXTRACTS_JSON}}
</slide_text_extracts>

<slide_image_inventory>
{{SLIDE_IMAGE_INVENTORY_JSON}}
</slide_image_inventory>

<transcript_segments>
{{TRANSCRIPT_SEGMENTS_JSON}}
</transcript_segments>

Output requirements:
- one ordered note section per approved topic unit
- high-yield summary at the end
- include only lecture-grounded content
- include figures conservatively but usefully, especially for histology-like teaching
- output only JSON that matches the schema
```

## Required output semantics

### Note section body
Must:
- reflect what was taught
- preserve lecture order
- stay concise
- avoid timestamps

### Callouts
Allowed only:
- lecturer_stressed
- key_distinction
- clinical_correlate
- figure_takeaway
- mnemonic_from_lecturer

### Figures
For each included figure:
- choose a matching extracted asset
- provide grounded alt text
- provide grounded legend text
- attach to the correct note section

### High-yield summary
The summary must:
- be shorter than the full notes
- prioritize lecturer-stressed points
- avoid adding new facts

### Search excerpt
Each note section must include a 1-2 sentence lexical excerpt suitable for keyword search snippets.

## Postconditions

The consumer of this prompt may assume:
- note sections are render-ready
- note sections are search-ready
- figure placement decisions are explicit
- the summary is render-ready
