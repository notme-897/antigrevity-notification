import unittest
import asyncio
from agent_companion.models import EventPayload, AgentType, EventType, Severity
from agent_companion.config import Config
from agent_companion.dispatcher import EventDispatcher


class TestEventDispatcher(unittest.TestCase):

    def test_dispatcher_deduplication(self):
        async def run_test():
            config = Config()
            dispatcher = EventDispatcher(config)

            event1 = EventPayload(
                agent=AgentType.ANTIGRAVITY,
                event_type=EventType.WAITING_FOR_INPUT,
                title="Test Input",
                message="Please confirm action",
                severity=Severity.CRITICAL
            )

            res1 = await dispatcher.dispatch(event1)
            self.assertTrue(res1)

            res2 = await dispatcher.dispatch(event1)
            self.assertFalse(res2)

            await dispatcher.close()

        asyncio.run(run_test())


if __name__ == "__main__":
    unittest.main()
