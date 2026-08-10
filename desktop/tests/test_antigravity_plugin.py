import unittest
from agent_companion.plugins.antigravity import AntigravityPlugin
from agent_companion.models import AgentType, EventType, Severity


class TestAntigravityPlugin(unittest.TestCase):

    def test_antigravity_plugin_parse_line(self):
        plugin = AntigravityPlugin()
        input_line = '{"type": "USER_INPUT", "status": "PENDING", "content": "Help required"}'
        event = plugin._parse_log_line(input_line)

        self.assertIsNotNone(event)
        self.assertEqual(event.agent, AgentType.ANTIGRAVITY)
        self.assertEqual(event.event_type, EventType.WAITING_FOR_INPUT)
        self.assertEqual(event.severity, Severity.CRITICAL)

    def test_antigravity_plugin_parse_completed(self):
        plugin = AntigravityPlugin()
        done_line = '{"type": "PLANNER_RESPONSE", "status": "DONE", "content": "Done work"}'
        event = plugin._parse_log_line(done_line)

        self.assertIsNotNone(event)
        self.assertEqual(event.event_type, EventType.TASK_COMPLETED)
        self.assertEqual(event.severity, Severity.INFO)


if __name__ == "__main__":
    unittest.main()
