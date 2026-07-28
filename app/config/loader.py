from pathlib import Path
from typing import Any

import yaml

from app.core.exceptions import ConfigurationError


class ConfigLoader:
    """Loads YAML configuration files."""

    @staticmethod
    def load_yaml(path: Path) -> dict[str, Any]:
        """Load a YAML configuration file."""

        try:
            if not path.exists():
                raise ConfigurationError(f"Configuration file not found: {path}")

            with path.open("r", encoding="utf-8") as file:
                data = yaml.safe_load(file)

            if data is None:
                return {}

            if not isinstance(data, dict):
                raise ConfigurationError(f"Configuration file must contain a YAML mapping: {path}")

            return data

        except yaml.YAMLError as ex:
            raise ConfigurationError(f"Invalid YAML in configuration file: {path}") from ex

        except OSError as ex:
            raise ConfigurationError(f"Unable to read configuration file: {path}") from ex
