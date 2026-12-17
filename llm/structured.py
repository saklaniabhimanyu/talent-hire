import json
import logging
from typing import TypeVar

from pydantic import BaseModel, ValidationError

from .client import LLMClient, LLMError

log = logging.getLogger(__name__)
M = TypeVar("M", bound=BaseModel)


def _json_object(raw: str) -> dict:
    start, end = raw.find("{"), raw.rfind("}")
    if start == -1 or end <= start:
        raise ValueError("no JSON object in reply")
    value = json.loads(raw[start:end + 1])
    if not isinstance(value, dict):
        raise ValueError("reply is not a JSON object")
    return value


def complete_model(client: LLMClient, system: str, user: str, model: type[M], max_tokens: int = 4000) -> M:
    error = ""
    for attempt in (1, 2):
        prompt = user if attempt == 1 else f"{user}\n\nPrevious reply was invalid ({error}). Return only valid JSON."
        try:
            return model.model_validate(_json_object(client.complete(system, prompt, max_tokens)))
        except (ValueError, ValidationError) as exc:
            error = type(exc).__name__
            log.warning("invalid LLM output, attempt %d: %s", attempt, error)
    raise LLMError(f"invalid output after 2 attempts: {error}")
