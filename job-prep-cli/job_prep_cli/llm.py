"""LLM-backed note generation via the OpenAI-compatible chat completions API.

Uses plain ``requests`` (no SDK dependency). Configuration is via environment
variables:

- ``OPENAI_API_KEY``  required for ``--use-llm``
- ``OPENAI_MODEL``    model name, default ``gpt-4o-mini``
- ``OPENAI_BASE_URL`` API base URL, default ``https://api.openai.com/v1``
  (set this to point at proxies, local models or compatible providers)

The built-in content template is used as a structural outline and the model is
asked to rewrite it into fresh, original, interview-focused notes.
"""

from __future__ import annotations

import os

import requests

from . import structure
from .structure import SECTION_LABELS

DEFAULT_MODEL = "gpt-4o-mini"
DEFAULT_BASE_URL = "https://api.openai.com/v1"

SYSTEM_PROMPT = (
    "You are an expert full-stack developer and technical writer helping a software engineer "
    "prepare for a 15-20 LPA job in the current Indian market. Rewrite the supplied outline into "
    "fresh, original, interview-focused Markdown study notes.\n"
    "Rules:\n"
    "- Use clear, plain-English explanations.\n"
    "- Include code snippets in language-marked fenced blocks where useful.\n"
    "- Do not use emojis anywhere.\n"
    "- Do not add a table of contents, a 'Related Topics' section, or a generation footer.\n"
    "- Keep the '## Further Reading' section at the end with 4-6 real hyperlinks formatted as "
    "'- [Title](URL) - short description'.\n"
    "- Write original text; never copy sentences verbatim from any source material.\n"
    "- Target comprehensive-but-concise notes: deep enough for interviews, quick to revise."
)


def llm_available() -> bool:
    return bool(os.environ.get("OPENAI_API_KEY", "").strip())


def generate_with_llm(section: str, topic: structure.Topic, template_body: str, sources_text: str = "") -> str:
    """Generate a fresh note body for ``topic`` and return the markdown text."""
    api_key = os.environ["OPENAI_API_KEY"].strip()
    model = os.environ.get("OPENAI_MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL
    base_url = os.environ.get("OPENAI_BASE_URL", DEFAULT_BASE_URL).strip() or DEFAULT_BASE_URL

    user_prompt = (
        f"Topic: {topic.title}\n"
        f"Section: {SECTION_LABELS.get(section, section)}\n\n"
        f"Outline to expand and rewrite into fresh notes:\n\n{template_body}"
    )
    if sources_text:
        user_prompt += (
            "\n\nReference material fetched from the web (summarise the key ideas, "
            "do not copy verbatim):\n\n" + sources_text
        )

    response = requests.post(
        f"{base_url.rstrip('/')}/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={
            "model": model,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.4,
        },
        timeout=180,
    )
    response.raise_for_status()
    content = response.json()["choices"][0]["message"]["content"].strip()
    if not content:
        raise RuntimeError(f"LLM returned an empty response for {topic.title}")
    return content
