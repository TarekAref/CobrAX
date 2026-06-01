# Runbook — Restart Ollama

## Purpose

This runbook explains how to verify and restart Ollama when CobraX Core cannot reach the local model engine.

## When to Use This

Use this runbook when:

- CobraX Python app returns a connection error.
- Ollama stops responding.
- localhost:11434 or 127.0.0.1:11434 does not respond.
- The local model does not generate a response.

## Step 1 — Check Ollama API

Run:

curl http://localhost:11434/api/tags

## What success looks like

You should see JSON output listing local models, such as:

- llama3.2:3b
- cobrax-cto

## Step 2 — Start Ollama Manually

Run:

ollama serve

If you see:

address already in use

that usually means Ollama is already running.

## Step 3 — Verify Models

Run:

ollama list

## What success looks like

You should see:

- cobrax-cto
- llama3.2:3b

## Step 4 — Re-run CobraX

Run:

python3 src/main.py --model cobrax-cto

## Success Criteria

CobraX returns a valid response from the local cobrax-cto model.
