"""Plugin Registry for dynamic discovery and instantiation of agent plugins."""

import logging
from typing import Dict, Type, List, Optional, Any
from .base import BaseAgentPlugin
from .antigravity import AntigravityPlugin
from .claude_code import ClaudeCodePlugin
from .cursor import CursorPlugin
from .aider import AiderPlugin
from .gemini_cli import GeminiCLIPlugin
from .openai_codex import OpenAICodexPlugin
from .copilot import GitHubCopilotPlugin
from .windsurf import WindsurfPlugin
from .continue_dev import ContinueDevPlugin
from .anything_llm import AnythingLLMPlugin
from .generic_log import GenericLogPlugin

logger = logging.getLogger(__name__)


class PluginRegistry:
    """Central registry mapping plugin identifiers to plugin classes."""

    _PLUGINS: Dict[str, Type[BaseAgentPlugin]] = {
        "antigravity": AntigravityPlugin,
        "claude_code": ClaudeCodePlugin,
        "cursor": CursorPlugin,
        "aider": AiderPlugin,
        "gemini_cli": GeminiCLIPlugin,
        "openai_codex": OpenAICodexPlugin,
        "github_copilot": GitHubCopilotPlugin,
        "windsurf": WindsurfPlugin,
        "continue_dev": ContinueDevPlugin,
        "anything_llm": AnythingLLMPlugin,
        "generic": GenericLogPlugin,
    }

    @classmethod
    def register(cls, name: str, plugin_cls: Type[BaseAgentPlugin]):
        cls._PLUGINS[name.lower()] = plugin_cls

    @classmethod
    def get_plugin(cls, name: str, config: Optional[Dict[str, Any]] = None) -> Optional[BaseAgentPlugin]:
        plugin_cls = cls._PLUGINS.get(name.lower())
        if not plugin_cls:
            logger.warning(f"Plugin '{name}' not found in registry.")
            return None
        return plugin_cls(config)

    @classmethod
    def create_active_plugins(cls, active_names: List[str], plugin_settings: Dict[str, Any]) -> List[BaseAgentPlugin]:
        instances = []
        for name in active_names:
            settings = plugin_settings.get(name, {})
            instance = cls.get_plugin(name, settings)
            if instance:
                instances.append(instance)
        return instances
