# CobraX Security Rules

## Purpose

This runbook defines basic security rules for CobraX Core development.

## Rule 1 — No API Keys in Code

- Never hardcode credentials.
- Never commit API keys, tokens, private keys, passwords, or secrets.
- Use environment variables for sensitive configuration.
- Use .env files locally, but never commit .env.

## Rule 2 — Required .gitignore Entries

The .gitignore file must include:

- .env
- .venv/
- venv/
- *.key
- *.pem
- secrets/
- private/
- client_data/
- logs/
- *.log

## Rule 3 — ZDR-Minded Pre-Push Check

Before every push, ask:

1. Does this code call any external URL?
2. Does this code log user input?
3. Does this code store prompts or responses?
4. Does this code expose secrets, tokens, or keys?
5. Does this code push private IP to a public system?

If yes to any question, pause and review before pushing.

## Rule 4 — Localhost Preference

CobraX Core should prefer local endpoints such as:

- http://127.0.0.1:11434
- http://localhost:11434

External APIs must be reviewed before use.

## Rule 5 — Sensitive Data Rule

Do not commit:

- API keys
- passwords
- tokens
- private keys
- customer data
- proprietary workflows
- legal documents
- personal sensitive data
