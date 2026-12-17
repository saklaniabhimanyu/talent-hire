import logging
import os
from typing import Protocol

log = logging.getLogger(__name__)


class LLMError(Exception):
    pass


class LLMClient(Protocol):
    def complete(self, system: str, user: str, max_tokens: int, json_mode: bool = True) -> str: ...


class GroqClient:
    def __init__(self, model: str | None = None, api_key: str | None = None, timeout: float = 60.0, max_retries: int = 8, reasoning_effort: str | None = None):
        key = api_key or os.environ.get("GROQ_API_KEY")
        if not key:
            raise LLMError("GROQ_API_KEY is not set")
        from groq import Groq

        self.model = model or os.environ.get("LLM_MODEL", "openai/gpt-oss-120b")
        self.reasoning_effort = reasoning_effort or os.environ.get("REASONING_EFFORT", "low")
        # The SDK waits for Groq's retry-after on 429 responses.
        self._client = Groq(api_key=key, timeout=timeout, max_retries=max_retries)

    def complete(self, system: str, user: str, max_tokens: int, json_mode: bool = True) -> str:
        extra: dict = {}
        if "gpt-oss" in self.model:
            extra["reasoning_effort"] = self.reasoning_effort
        if json_mode:
            extra["response_format"] = {"type": "json_object"}
        try:
            reply = self._client.chat.completions.create(
                model=self.model, temperature=0, max_completion_tokens=max_tokens,
                messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
                **extra)
            choice = reply.choices[0]
        except Exception as exc:
            raise LLMError(f"{type(exc).__name__} status={getattr(exc, 'status_code', None)}") from exc
        if reply.usage:
            log.info("tokens in=%s out=%s", reply.usage.prompt_tokens, reply.usage.completion_tokens)
        if choice.finish_reason == "length":
            raise LLMError("response hit the token limit")
        return choice.message.content or ""
