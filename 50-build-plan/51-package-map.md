# Package Map

Packages must be implemented in order unless an explicit dependency note says otherwise.

## Build order

1. `52-p01-foundations-db.md`
2. `53-p02-auth-approval.md`
3. `54-p03-user-browse-notes.md`
4. `55-p04-study-questions-tags.md`
5. `56-p05-search-topic-practice.md`
6. `57-p06-custom-quizzes.md`
7. `58-p07-admin-web-ops.md`
8. `59-p08-local-cli-skeleton.md`
9. `60-p09-transcription-normalization.md`
10. `61-p10-docgen-and-prompts.md`
11. `62-p11-validation-local-review.md`
12. `63-p12-import-versioning.md`
13. `64-p13-analytics-reporting.md`
14. `65-p14-hardening-release.md`

## Dependency summary

- P02 depends on P01
- P03 depends on P01 and P02
- P04 depends on P03
- P05 depends on P03 and P04
- P06 depends on P04 and P05
- P07 depends on P01 and P02
- P08 may start after P01
- P09 depends on P08
- P10 depends on P08 and P09
- P11 depends on P10
- P12 depends on P03, P07, P08, P10, and P11
- P13 depends on P04, P05, P06, and P07
- P14 depends on all prior packages

## Package design rules

Every package card includes:
- scope
- excluded scope
- data/contracts touched
- files/modules expected
- acceptance criteria
- definition of done
