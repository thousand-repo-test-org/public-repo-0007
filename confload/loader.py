"""Layered config loader: defaults <- file <- environment variables."""

import json
import os
from typing import Any


class ConfigError(Exception):
    pass


def _coerce(raw: str, template: Any) -> Any:
    if isinstance(template, bool):
        return raw.lower() in ("1", "true", "yes", "on")
    if isinstance(template, int):
        return int(raw)
    if isinstance(template, float):
        return float(raw)
    if isinstance(template, list):
        return [item.strip() for item in raw.split(",") if item.strip()]
    return raw


def _flatten(prefix: str, tree: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, value in tree.items():
        path = f"{prefix}.{key}" if prefix else key
        if isinstance(value, dict):
            out.update(_flatten(path, value))
        else:
            out[path] = value
    return out


class Config:
    def __init__(self, defaults: dict[str, Any], env_prefix: str = "APP"):
        self._values = _flatten("", defaults)
        self._env_prefix = env_prefix

    def load_file(self, path: str, required: bool = False) -> None:
        if not os.path.exists(path):
            if required:
                raise ConfigError(f"required config file {path!r} not found")
            return
        with open(path) as f:
            overrides = _flatten("", json.load(f))
        for key, value in overrides.items():
            if key not in self._values:
                raise ConfigError(f"unknown config key {key!r} in {path}")
            self._values[key] = value

    def apply_env(self) -> None:
        for key, current in self._values.items():
            env_key = f"{self._env_prefix}_{key.replace('.', '_').upper()}"
            raw = os.environ.get(env_key)
            if raw is not None:
                self._values[key] = _coerce(raw, current)

    def get(self, key: str) -> Any:
        if key not in self._values:
            raise ConfigError(f"unknown config key {key!r}")
        return self._values[key]

    def as_dict(self) -> dict[str, Any]:
        return dict(self._values)
