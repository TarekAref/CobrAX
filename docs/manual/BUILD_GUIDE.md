# CobraX Core Build Guide

| Field       | Value                     |
|-------------|---------------------------|
| Version     | 0.1.0                     |
| Author      | CEO — Maatrix / FoundrySO |
| Created     | June 2026                 |
| Status      | Active Build              |
| Repo        | FoundryGuard/CobrAX       |

## Purpose

This manual documents how CobraX Core is being built step by step.

CobraX Core is the technical foundation for Maatrix / FoundrySO's local-first AI agent system.

## Build Philosophy

- Local-first
- Privacy-first
- ZDR-minded, but not falsely claiming guaranteed ZDR
- Human-in-the-loop
- Simple before complex
- Python as the product engine
- Ollama as the local model runtime
- Git as version-control memory
- Open WebUI as the local cockpit

## Documentation Format

Every build step should include:

1. What is it?
2. Why are we doing it?
3. Command or action
4. What success looks like
5. How to verify it
6. How to document the result

## Current Architecture

WSL2 Ubuntu
↓
Python virtual environment
↓
CobraX Core app
↓
Local Ollama server
↓
Custom model: cobrax-cto

## Future Agent Architecture

User Input
↓
CobraX Python App
↓
Agent Decision Layer
↓
Local Ollama → cobrax-cto
↓
Response Handler
↓
Output

## Product Vision

CobraX Core exists to give Maatrix / FoundrySO a fully local, private AI system that:

- Operates without cloud dependency for sensitive IP
- Protects company data by design
- Runs AI agents locally using Ollama
- Scales from one founder to a future enterprise team

Primary user: internal engineering team  
Secondary user: future enterprise clients

## Source of Truth Rule

The local WSL repository is the source of truth for active CobraX development.

Generated files from Codex or other tools are not considered part of CobraX until they:

1. Exist locally
2. Pass review
3. Are committed
4. Are pushed to GitHub

## Git Hygiene

Git does not track empty folders. CobraX uses .gitkeep placeholder files to preserve required documentation folders.

## Current Milestones

- WSL2 configured
- Python virtual environment created
- Ollama installed locally
- llama3.2:3b pulled locally
- CobraX Python app connected to Ollama
- Custom cobrax-cto model created
- Git repository initialized
- GitHub private repo connected

## Next Milestone

Connect cobrax-cto to Open WebUI as the local cockpit while keeping Python as the product engine.
