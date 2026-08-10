import unittest
from agent_companion.plugins.registry import PluginRegistry
from agent_companion.models import AgentType


class TestPluginRegistry(unittest.TestCase):

    def test_registry_lookup(self):
        plugin = PluginRegistry.get_plugin("antigravity")
        self.assertIsNotNone(plugin)
        self.assertEqual(plugin.agent_type, AgentType.ANTIGRAVITY)

    def test_create_active_plugins(self):
        plugins = PluginRegistry.create_active_plugins(
            ["antigravity", "claude_code", "cursor"],
            {}
        )
        self.assertEqual(len(plugins), 3)


if __name__ == "__main__":
    unittest.main()
