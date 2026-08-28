"""Declarative validation for loaded config values."""

from typing import Any, Callable

from .loader import Config, ConfigError

Validator = Callable[[Any], bool]


def positive(value: Any) -> bool:
    return isinstance(value, (int, float)) and value > 0


def non_empty(value: Any) -> bool:
    return bool(value)


def one_of(*allowed: Any) -> Validator:
    def check(value: Any) -> bool:
        return value in allowed
    return check


def validate(config: Config, schema: dict[str, Validator]) -> None:
    errors = []
    for key, validator in schema.items():
        try:
            value = config.get(key)
        except ConfigError:
            errors.append(f"{key}: missing")
            continue
        if not validator(value):
            errors.append(f"{key}: invalid value {value!r}")
    if errors:
        raise ConfigError("config validation failed: " + "; ".join(errors))
