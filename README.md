# CobraX Local AI

Production-oriented Python CLI for checking and querying a local Ollama model.

## Requirements

- Python 3.11 or newer
- A running Ollama server
- The base model pulled locally
- The custom `cobrax-CTO` model created locally

```bash
ollama pull llama3.2:3b
ollama create cobrax-CTO -f models/cobrax-CTO.Modelfile
```

## Install

```bash
python -m pip install -e .
```

For development tools:

```bash
python -m pip install -e '.[dev]'
```

## Usage

Run the default local status prompt against the custom `cobrax-CTO` model:

```bash
cobrax-local-ai
```

Run a health check suitable for scripts, containers, or deployment probes:

```bash
cobrax-local-ai --health-check
```

Configure the model, host, timeout, or prompt:

```bash
OLLAMA_MODEL=cobrax-CTO \
OLLAMA_HOST=http://localhost:11434 \
OLLAMA_TIMEOUT_SECONDS=30 \
cobrax-local-ai --prompt "Confirm operational status."
```


## Creating the `cobrax-CTO` local model

The custom model is defined in `models/cobrax-CTO.Modelfile`. It uses
`llama3.2:3b` as the local base model and adds a factory-ready CobraX CTO
system prompt plus production-oriented generation parameters.

Create or refresh the local model from the repository root:

```bash
ollama pull llama3.2:3b
ollama create cobrax-CTO -f models/cobrax-CTO.Modelfile
```

Factory-ready behavior baked into the Modelfile:

- Uses a pinned base tag, `llama3.2:3b`, instead of an untagged model name.
- Keeps responses deterministic enough for engineering work with `temperature 0.3`.
- Centers CobraX Core around local-first Python, Ollama, Git, Markdown, JSON,
  SQLite, and WSL2 Ubuntu.
- Treats third-party MCP servers, tools, plugins, packages, and scripts as
  untrusted until reviewed.
- Avoids model-generated claims about cloud access, network access, legal
  authority, or external data-retention guarantees.

Confirm Ollama can run it directly:

```bash
ollama run cobrax-CTO "Identify yourself and summarize your operating rules."
```

Then run CobraX against that local model:

```bash
python src/main.py --model cobrax-CTO
```

If you installed the package, this is equivalent:

```bash
cobrax-local-ai --model cobrax-CTO
```

## Copying `src/main.py` into WSL

Do not paste the contents of `src/main.py` directly at the shell prompt. The
terminal runs each pasted line as a command, so a Python docstring line such as
`"""Production-oriented local Ollama health-check client for CobraX."""` will
produce `command not found`.

Instead, open the file in an editor and paste the Python code there:

```bash
cd ~/CobraX_Core
mkdir -p src
nano src/main.py
```

After saving the file, run it with Python:

```bash
python -m py_compile src/main.py
python src/main.py
```

If the project was installed with `python -m pip install -e .`, you can also run
the console command:

```bash
cobrax-local-ai
```

## Configuration

| Option | Environment variable | Default |
| --- | --- | --- |
| `--model` | `OLLAMA_MODEL` | `cobrax-CTO` |
| `--prompt` | `COBRAX_PROMPT` | Safe operational-status prompt |
| `--timeout` | `OLLAMA_TIMEOUT_SECONDS` | `30` |
| `--host` | `OLLAMA_HOST` | Ollama client default |
| `--log-level` | `LOG_LEVEL` | `INFO` |

## Data retention policy

The CLI sends prompts only to the configured local Ollama endpoint. This CLI does
not intentionally persist prompts or responses. Review Ollama server logs and
your deployment environment for any additional retention behavior.

The model is not asked to invent or describe compliance policy. Operational
policy is defined by this application and its deployment configuration.


## Troubleshooting

### `SyntaxError: invalid decimal literal` on an `index ...` line

If Python reports an error similar to this:

```text
File "src/main.py", line 3
  index 0000000000000000000000000000000000000000..316a7cfd34c2bcc2262ef3891f2ce18630beee2a
                                                    ^
SyntaxError: invalid decimal literal
```

then git patch metadata was pasted into `src/main.py`. Lines such as
`diff --git ...`, `index ...`, `--- ...`, `+++ ...`, and `@@ ...` are not
Python code. Replace the file with the clean version from this repository, or
apply patches with `git apply` instead of pasting the diff into the editor.

Before running the CLI, you can confirm the source file parses correctly:

```bash
python -m py_compile src/main.py
```

## Development checks

```bash
python -m pytest
ruff check .
```
