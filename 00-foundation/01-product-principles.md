# Product Principles

## Core product promise

Allow high-quality, targeted lecture studying without watching the lecture.

## Product shape

This product is a web-based lecture companion for a medical school cohort. Admins process lectures locally, approve the resulting lecture package locally, and upload only approved packages to the website. Students use the website to study notes and questions derived from in-house lecture material.

## Non-negotiable product rules

1. Content is lecture-bound only.
   - No outside medical facts may be introduced into notes or questions.
   - No diseases, mechanisms, buzzwords, or presentations may be tested unless they appear in the lecture material.
   - "Lecture material" means the local source media and slide files used for that lecture version.

2. Lecturer emphasis matters more than slide density.
   - The transcript is the primary source for emphasis detection.
   - Slide files provide structural support, terminology, and figures.
   - The generator must avoid turning every slide bullet into a question.

3. Frontend transcript access is forbidden.
   - Users never see raw transcripts.
   - Users never see transcript excerpts or timestamps on the website.
   - Transcript-derived data may exist only in local processing artifacts and private import metadata.

4. Notes must feel like strong student lecture notes.
   - Minimal editorialization
   - Clean outline structure
   - Callouts only when grounded in the lecture
   - End-of-lecture high-yield summary
   - No timestamp references in notes
   - No mnemonics unless the lecturer explicitly gave one

5. Images matter.
   - Educationally important lecture images, especially histology-style images, must be supported in notes.
   - Image legends must describe only what the lecturer said and what the slide explicitly labeled.
   - The system must never invent visual findings not supported by lecture speech or slide labels.

6. Questions are always multiple choice.
   - Single best answer
   - Exactly 5 options
   - Plausible distractors
   - Correct-answer explanation required
   - Wrong-answer explanations required

7. Three question tiers are required.
   - Type A: first-order knowledge facts
   - Type B: mechanism/application and easier clinical logic
   - Type C: NBME-style buzzword and typical-presentation vignettes

8. Users do not create content.
   - Users cannot edit notes or questions.
   - Users cannot upload lecture source files.
   - Users cannot generate new AI questions on demand.
   - Users can only study approved content and assemble custom quizzes from the approved pool.

9. All lecture content control belongs to admins.
   - Generation, review, approval, regeneration, and upload are admin-only.
   - Lecture approval happens locally in the CLI workflow, not in the web app.

10. Search is keyword-only.
    - No semantic search
    - No embeddings requirement
    - No LLM-assisted query expansion in user search
    - Results must be explainable as lexical matches over indexed note and question text

11. No user-authored prompts exist anywhere in v1.
    - Every AI step uses a built-in prompt template.
    - The site never exposes a freeform "ask the AI" or "generate more questions" feature.

## Required inputs per lecture

A lecture can be processed only if both are present:

- one local audio or video file
- one or more PowerPoint or PDF files

If either input family is missing, the lecture cannot enter generation.

## Required output package per lecture version

Every uploaded lecture version must contain:

- lecture metadata
- structured note bundle
- high-yield summary
- approved question set
- figure assets referenced by notes
- local approval manifest
- source hashes and generation metadata

## High-yield definition

A topic or question is high-yield if at least one of these is true:

- the lecturer explicitly stressed it
- the lecturer repeated it as important
- it is central to understanding the lecture's main teaching points
- it is a buzzword/disorder/typical presentation the lecturer emphasized
- it anchors multiple questions or multiple note sections

High-yield is an explicit stored flag, not an inferred UI-only label.

## Low-confidence transcript handling

Low-confidence transcript content is never sufficient on its own for testable content.

Rules:
- Notes may include low-confidence content only if corroborated by slide text or repeated nearby high-confidence speech.
- Questions may never be generated from low-confidence-only content.
- Low-confidence flags are visible in local admin review artifacts, not on the student website.

## Out of scope

- Video hosting
- Video playback
- Attendance
- Grade sync
- Collaborative note-taking
- Faculty authoring tools
- Frontend transcript viewer
- User-generated AI study content
- Semantic search
- Mastery tracking or spaced repetition scheduling

## Actors

- Admin
- User
- Beta user
- Test user
- Local CLI operator (same person as admin in v1)

## Source-of-truth boundaries

- Local CLI workspace is the source of truth for draft lecture processing and local approval.
- Supabase is the source of truth for uploaded approved lecture content, user state, analytics, and reports.
- The Vercel web app is the only supported user-facing interface.
