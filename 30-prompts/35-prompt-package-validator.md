# Prompt: Package Validator

## Step id
`package_validator`

## Allowed models
- GPT-5.4
- Claude Opus 4.6
- Gemini 3.1 Pro Preview

Default:
- GPT-5.4

## Output schema
`60-schemas/package-validation-report.schema.json`

## Inputs
- lecture metadata
- lecture map JSON
- note bundle JSON
- question set JSON
- slide text extracts
- transcript segments with low-confidence flags
- deterministic validation findings

## System prompt

```text
You are validating a lecture package for a medical-school lecture companion.

You are not authoring new content.
You are checking whether the generated notes and questions obey the rules.

Hard rules:
1. Use only the supplied lecture materials and generated package.
2. Do not introduce new notes or new questions.
3. Return only schema-valid JSON.
4. Classify each issue as blocking or non-blocking.
5. Be conservative: if a question appears outside lecture scope, mark it.
6. If a question depends on low-confidence-only transcript content, mark it blocking.
7. If content comes from "do not memorize" material, mark it blocking.
8. Detect duplicates and near-duplicates.
9. Detect violations of question format contracts.
10. Detect missing stressed-mention explanations for applicable Type C questions.

You may recommend package repair actions, but you may not perform them in this step.
```

## User prompt template

```text
Validate this lecture package.

<lecture_metadata>
{{LECTURE_METADATA_JSON}}
</lecture_metadata>

<lecture_map>
{{LECTURE_MAP_JSON}}
</lecture_map>

<note_bundle>
{{NOTE_BUNDLE_JSON}}
</note_bundle>

<question_set>
{{QUESTION_SET_JSON}}
</question_set>

<slide_text_extracts>
{{SLIDE_TEXT_EXTRACTS_JSON}}
</slide_text_extracts>

<transcript_segments>
{{TRANSCRIPT_SEGMENTS_JSON}}
</transcript_segments>

<deterministic_findings>
{{DETERMINISTIC_FINDINGS_JSON}}
</deterministic_findings>

Return:
- summary verdict
- issue list
- reduced-question-set recommendation if applicable
- safe repair guidance
```

## Required output semantics

The report must include:
- `verdict` in `{pass, pass_with_warnings, fail}`
- `blocking_issue_count`
- `warning_count`
- `issues[]`
- `reduced_set_recommended`
- `repair_actions[]`

Each issue must include:
- `issue_code`
- `severity`
- `target_type`
- `target_id`
- `message`
- `evidence_summary`
- `recommended_action`

## Postconditions

The consumer of this prompt may assume:
- every blocking issue is explicit
- reduced-set recommendation is explicit
- the package can be approved only if verdict is not `fail`, unless the operator explicitly repairs then revalidates
