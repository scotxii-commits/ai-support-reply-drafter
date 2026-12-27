# AI Support Reply Drafter

A small, self-made Python demo by Mohammed Abdelsalam that detects the intent and tone of a synthetic support message and drafts a reply from a clear template.

## What it does

- Detects refund, login, delivery, cancellation, thanks, or general intent.
- Detects polite, neutral, or frustrated tone and adds an apology when needed.
- Always marks drafts as needing human review before sending.

## Honest scope

- Learning/demo project, not a client or production system.
- All messages are synthetic. No customer data, credentials, or API keys.
- Templates make no promises about refunds, deliveries, or account changes; a person must verify facts first.

## Run

```bash
python drafter.py
python -m unittest -v
```

## Files

- `drafter.py` — intent/tone detection, templates, synthetic messages.
- `test_drafter.py` — unit tests for intent, tone, and human-review flag.
