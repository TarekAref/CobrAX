#!/usr/bin/env python3
"""Production-oriented local Ollama health-check client for CobraX."""

from __future__ import annotations

import argparse
import logging
import os
import sys
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any, Protocol

import ollama

DEFAULT_MODEL = "cobrax-cto"
DEFAULT_TIMEOUT_SECONDS = 30.0
DEFAULT_PROMPT = "Confirm your operational status and state your model name."
DATA_RETENTION_POLICY = (
    "Prompts are sent only to the configured local Ollama endpoint. This CLI does "
    "not intentionally persist prompts or responses. Review Ollama server logs and "
    "your deployment environment for any additional retention behavior."
)

LOGGER = logging.getLogger("cobrax")


class OllamaChatClient(Protocol):
    """Protocol for an Ollama-compatible chat client."""

    def chat(self, *, model: str, messages: list[dict[str, str]]) -> dict[str, Any]:
        """Send chat messages to a model and return an Ollama response."""


@dataclass(frozen=True)
class AppConfig:
    """Runtime configuration for the CobraX Ollama client."""

    model: str
    prompt: str
    timeout_seconds: float
    host: str | None
    health_check: bool


class CobraXError(RuntimeError):
    """Base exception for expected CobraX runtime failures."""


class InvalidOllamaResponseError(CobraXError):
    """Raised when Ollama returns an unexpected response shape."""


def positive_float(value: str) -> float:
    """Parse a positive float for argparse."""
    try:
        parsed = float(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be a number") from exc

    if parsed <= 0:
        raise argparse.ArgumentTypeError("must be greater than zero")

    return parsed


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(
        description="Query a local Ollama model or verify CobraX local AI readiness."
    )
    parser.add_argument(
        "--model",
        default=os.getenv("OLLAMA_MODEL", DEFAULT_MODEL),
        help=f"Ollama model to use. Defaults to OLLAMA_MODEL or {DEFAULT_MODEL!r}.",
    )
    parser.add_argument(
        "--prompt",
        default=os.getenv("COBRAX_PROMPT", DEFAULT_PROMPT),
        help="Prompt to send. Defaults to COBRAX_PROMPT or a safe status prompt.",
    )
    parser.add_argument(
        "--timeout",
        type=positive_float,
        default=positive_float(
            os.getenv("OLLAMA_TIMEOUT_SECONDS", str(DEFAULT_TIMEOUT_SECONDS))
        ),
        help=(
            "Ollama request timeout in seconds. Defaults to "
            "OLLAMA_TIMEOUT_SECONDS or 30."
        ),
    )
    parser.add_argument(
        "--host",
        default=os.getenv("OLLAMA_HOST"),
        help="Ollama host URL. Defaults to OLLAMA_HOST or the Ollama client default.",
    )
    parser.add_argument(
        "--health-check",
        action="store_true",
        help="Only verify that the configured model returns a valid response.",
    )
    parser.add_argument(
        "--log-level",
        default=os.getenv("LOG_LEVEL", "INFO"),
        choices=("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"),
        help="Logging verbosity. Defaults to LOG_LEVEL or INFO.",
    )
    return parser


def configure_logging(level: str) -> None:
    """Configure process logging."""
    logging.basicConfig(
        level=level,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )


def config_from_args(args: argparse.Namespace) -> AppConfig:
    """Create application configuration from parsed CLI arguments."""
    return AppConfig(
        model=args.model,
        prompt=args.prompt,
        timeout_seconds=args.timeout,
        host=args.host,
        health_check=args.health_check,
    )


def make_client(config: AppConfig) -> OllamaChatClient:
    """Create an Ollama client with production configuration."""
    client_kwargs: dict[str, Any] = {"timeout": config.timeout_seconds}
    if config.host:
        client_kwargs["host"] = config.host

    return ollama.Client(**client_kwargs)


def extract_content(response):
    """
    Extract assistant text from an Ollama chat response.

    Supports both:
    - object-style responses from the Ollama Python package
    - dictionary-style responses from raw JSON
    """

    # Object-style response: response.message.content
    if hasattr(response, "message") and response.message:
        message = response.message

        if hasattr(message, "content") and message.content:
            return message.content.strip()

        if isinstance(message, dict) and message.get("content"):
            return message["content"].strip()

    # Dictionary-style response: response["message"]["content"]
    if isinstance(response, dict):
        message = response.get("message")

        if isinstance(message, dict) and message.get("content"):
            return message["content"].strip()

        if response.get("response"):
            return response["response"].strip()

    raise InvalidOllamaResponseError(
        "Ollama response did not include readable assistant content."
    )

def query_ollama(client: OllamaChatClient, *, model: str, prompt: str) -> str:
    """Query Ollama and return validated assistant content."""
    response = client.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    return extract_content(response)


def run(config: AppConfig, client: OllamaChatClient) -> int:
    """Run the CobraX Ollama query workflow."""
    LOGGER.info("Initializing local AI connection.")
    LOGGER.info("Using Ollama model: %s", config.model)
    LOGGER.info("Data retention policy: %s", DATA_RETENTION_POLICY)

    try:
        content = query_ollama(client, model=config.model, prompt=config.prompt)
    except InvalidOllamaResponseError:
        LOGGER.exception("Ollama returned an invalid response.")
        return 1
    except (ollama.ResponseError, ConnectionError, TimeoutError):
        LOGGER.exception("Could not reach or query the Ollama engine.")
        return 1
    except Exception:
        LOGGER.exception("Unexpected failure while querying Ollama.")
        return 1

    if config.health_check:
        LOGGER.info("Health check succeeded.")
        return 0

    print("\n📥 [CobraX Response From Local Engine]:")
    print(content)
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)
    configure_logging(args.log_level)
    config = config_from_args(args)
    return run(config, make_client(config))


if __name__ == "__main__":
    sys.exit(main())
