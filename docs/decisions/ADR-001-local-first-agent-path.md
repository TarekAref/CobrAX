# ADR-001: Local-First Agentic AI Path

## Status

Accepted

## Decision Owner

CEO of Maatrix / FoundrySO

## Date

2026-05-29

## Decision

Maatrix / FoundrySO will move forward with Path 1: building a local-first, ZDR-minded AI agent foundation before moving into customer-facing products.

The technical codename for the first system is CobraX Core.

## Strategic Direction

The company will first build an internal AI team and local agent infrastructure before selling or deploying agents for customers.

The first internal agent is CobraX CTO.

## Core Architecture

- WSL2 Ubuntu for development
- Python for application logic
- Ollama for local model execution
- Custom local models using Ollama Modelfiles
- Git and GitHub private repository for version control
- Open WebUI as an optional local testing cockpit
- SQLite later for local structured memory/storage

## Security Position

The system is local-first and ZDR-minded.

The company will not claim guaranteed ZDR unless technically verified.

Sensitive data, private prompts, credentials, customer data, business plans, and proprietary workflows should not be sent to cloud systems unless explicitly sanitized.

## Current Rule

WebUI is a cockpit.
Python is the product engine.
Ollama is the local model runtime.
Git is the version-control memory.
CobraX CTO is the first internal technical agent.

## Next Milestone

Connect CobraX CTO to both:

1. Python CLI
2. Open WebUI local-only interface

Then begin building the interactive CobraX agent loop.
