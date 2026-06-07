# Runbook — Updating cobrax-cto

## Purpose

This runbook explains how to update the local `cobrax-cto` model safely and consistently.

Use it when you need to:

- Pull a refreshed local base model
- Rebuild `cobrax-cto` after editing `models/cobrax-cto/Modelfile`
- Verify the model still responds through Ollama and the CobraX Python CLI
- Keep local model behavior current without making unsupported real-time claims

## Important Rule

`cobrax-cto` is local-first and ZDR-minded, but not automatically guaranteed ZDR.

Do not claim guaranteed ZDR unless the workflow has been technically verified.

ZDR-minded operation requires all of the following:

- Ollama runs on a local endpoint such as `localhost:11434`
- Prompts and responses are not sent to external APIs
- Third-party MCP servers, hosted tools, plugins, and tunnels are disconnected or reviewed
- Logs do not store secrets, customer data, proprietary prompts, or full user input without Security review

## Prerequisites

Run all commands from the CobraX repository root in WSL2 Ubuntu:

```bash
cd ~/CobraX_Core
```

Confirm the expected model blueprint exists:

```bash
test -f models/cobrax-cto/Modelfile
```

Success means the command exits without printing an error.

## Method 1 — Base Model Update

### What is it?

Pulling the latest available local copy of the pinned base model tag used by `cobrax-cto`.

### Why?

The base model tag may receive provider-side improvements. Pulling it refreshes your local Ollama cache when an update is available.

### Command

```bash
ollama pull llama3.2:3b
ollama create cobrax-cto -f models/cobrax-cto/Modelfile
```

### What success looks like

- `ollama pull llama3.2:3b` completes without an error
- `ollama create cobrax-cto -f models/cobrax-cto/Modelfile` completes without an error
- `ollama list` shows `cobrax-cto` or the local base model assets

## Method 2 — Modelfile Behavior Update

### What is it?

Editing `models/cobrax-cto/Modelfile` to change the system prompt, parameters, or local operating rules.

### Why?

The Modelfile controls the reproducible CobraX CTO persona, privacy guidance, freshness rules, and deterministic engineering behavior.

### Command

```bash
nano models/cobrax-cto/Modelfile
ollama create cobrax-cto -f models/cobrax-cto/Modelfile
```

### What success looks like

- The Modelfile still starts from `FROM llama3.2:3b`
- The model rebuild finishes without an error
- A smoke test confirms the expected CobraX CTO behavior

## Method 3 — Knowledge Refresh Without Changing Weights

### What is it?

Keeping a local, reviewed knowledge folder with current notes, versions, security advisories, and architecture decisions.

### Why?

Offline models do not automatically know current facts. Fresh local context prevents outdated answers without connecting sensitive workflows to external services.

### Command

```bash
mkdir -p knowledge/current
nano knowledge/current/cobrax_update_notes.md
ollama run cobrax-cto "$(cat knowledge/current/cobrax_update_notes.md)

Using only the local notes above, summarize what CobraX should update next."
```

### What success looks like

- The model bases its answer only on the provided local notes
- The response does not claim unverified latest/current facts
- Any uncertain time-sensitive claim includes a verification step

## Verification

Run the full local verification sequence:

```bash
ollama list
ollama run cobrax-cto "Identify yourself and explain how you avoid outdated answers."
python src/main.py --model cobrax-cto --health-check
python src/main.py --model cobrax-cto
```

## Factory-Ready Acceptance Criteria

The update is acceptable when:

- `ollama create cobrax-cto -f models/cobrax-cto/Modelfile` succeeds
- `python src/main.py --model cobrax-cto --health-check` exits with status `0`
- `python src/main.py --model cobrax-cto` returns a valid local model response
- The model does not claim guaranteed ZDR unless the local workflow was verified
- The model does not claim latest/current facts unless current source material was provided

## Rollback

If the update fails:

1. Revert the Modelfile change with Git:

   ```bash
   git checkout -- models/cobrax-cto/Modelfile
   ```

2. Rebuild the previous known-good model:

   ```bash
   ollama create cobrax-cto -f models/cobrax-cto/Modelfile
   ```

3. Re-run health check:

   ```bash
   python src/main.py --model cobrax-cto --health-check
   ```

## Security Notes

- Do not paste secrets into prompts or local knowledge files
- Do not commit `.env`, `*.key`, `*.pem`, or `secrets/`
- Do not connect external tools or MCP servers without Security review
- If a workflow sends data outside localhost, stop and review `docs/runbooks/SECURITY_RULES.md`
