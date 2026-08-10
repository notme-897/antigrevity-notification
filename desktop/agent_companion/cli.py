"""CLI entry point for Agent Companion Desktop."""

import sys
import asyncio
import logging
import click
from pathlib import Path
from .config import Config
from .dispatcher import EventDispatcher
from .plugins.registry import PluginRegistry

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("agent-companion")


async def run_monitoring_loop(config_path: str):
    config = Config.load_from_file(config_path)
    dispatcher = EventDispatcher(config)

    # Dynamically instantiate plugins via PluginRegistry
    active_names = config.monitoring.active_plugins
    plugins = PluginRegistry.create_active_plugins(active_names, config.plugin_settings)

    logger.info(f"Loaded {len(plugins)} agent plugins ({', '.join(active_names)}). Starting monitoring loop...")

    # Start queue worker
    worker_task = asyncio.create_task(dispatcher.start_worker())

    try:
        while True:
            for plugin in plugins:
                if await plugin.is_agent_active():
                    async for event in plugin.poll_events():
                        logger.info(f"Detected event from {plugin.agent_type}: {event.title}")
                        await dispatcher.dispatch(event)
            await asyncio.sleep(config.monitoring.poll_interval)
    except asyncio.CancelledError:
        logger.info("Stopping monitoring loop...")
    finally:
        worker_task.cancel()
        await dispatcher.close()


@click.group()
def main():
    """Agent Companion Desktop CLI."""
    pass


@main.command()
@click.option("--config", "-c", default="config.yaml", help="Path to config.yaml file.")
def run(config: str):
    """Run the agent companion monitoring service."""
    try:
        asyncio.run(run_monitoring_loop(config))
    except KeyboardInterrupt:
        logger.info("Agent Companion desktop service stopped by user.")


if __name__ == "__main__":
    main()
