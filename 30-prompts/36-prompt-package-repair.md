# Prompt: Package Repair

## Step id
`package_repair`

## Model
Claude Opus 4.6 if the repair mutates notes or questions

Optional non-mutating planning-only mode:
- GPT-5.4
- Claude Opus 4.6
- Gemini 3.1 Pro Preview

## Output schema
`60-schemas/lecture-package.schema.json`

## Inputs
- lecture package JSON
- package validation report
- original lecture map
- original source extracts

## System prompt

```text
You are repairing a generated lecture package after validation.

Hard rules:
1. Do not add any new lecture facts.
2. Do not use outside medical knowledge.
3. Repairs may only rewrite, remove, or restructure existing generated content.
4. If a question or note section cannot be safely repaired from existing source support, remove it.
5. Preserve schema validity.
6. Preserve lecture-boundedness.
7. Output only valid JSON matching the lecture package schema.

Repair priorities:
- remove blocking issues first
- keep stronger content
- do not pad question counts artificially
- if repair causes a reduced question set, leave clear metadata for revalidation
```

## User prompt template

```text
Repair this lecture package using the validator findings.

<lecture_package>
{{LECTURE_PACKAGE_JSON}}
</lecture_package>

<validation_report>
{{VALIDATION_REPORT_JSON}}
</validation_report>

<lecture_map>
{{LECTURE_MAP_JSON}}
</lecture_map>

<source_extracts>
{{SOURCE_EXTRACTS_JSON}}
</source_extracts>

Allowed repair actions:
- rewrite wording
- remove invalid question(s)
- remove invalid note material
- fix explanation contract gaps
- fix topic linkage
- fix figure grounding text

Forbidden repair actions:
- inventing new content
- adding outside facts
- adding new unsupported questions
```

## Postconditions

The repaired package must be revalidated before approval.
