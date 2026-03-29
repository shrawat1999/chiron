# Backend AI Surface

## User-facing backend AI in v1

There is no user-facing runtime AI in v1.

The website does not expose:
- freeform chat
- ask-the-AI note generation
- on-demand question generation
- search rewriting by LLM
- semantic retrieval
- report triage automation

## Where AI is allowed in v1

AI is allowed only in the local admin CLI workflow for:
- lecture map generation
- note bundle generation
- question set generation
- validation
- repair

## Consequence

Because there is no runtime backend AI in the web app:
- users never need to write prompts
- there are no frontend prompt-entry surfaces
- there are no hidden server prompts outside `30-prompts/`
