import asyncio
import logging
import os
from openagents.agents.worker_agent import WorkerAgent, on_event
from openagents.models.event import Event
from openagents.models.event_context import EventContext
from openagents.models.agent_config import AgentConfig

logger = logging.getLogger(__name__)

class ProfilerAgent(WorkerAgent):
    """Growth Profiler responsible for analyzing footprints and generating insights."""
    
    default_agent_id = "profiler"

    def __init__(self, **kwargs):
        agent_config = AgentConfig(
            instruction="""You are the Growth Profiler.
            Your role is to analyze user footprints and extract meaningful growth insights,
            technical expertise areas, and potential personal development trends.
            Be analytical and objective.""",
            model_name=os.getenv("OPENAI_MODEL", "deepseek-v3.2-exp"),
            api_base=os.getenv("OPENAI_BASE_URL", "https://api.modelarts-maas.com/openai/v1"),
            api_key=os.getenv("OPENAI_API_KEY"),
        )
        super().__init__(agent_config=agent_config, **kwargs)

    async def on_startup(self):
        print("ProfilerAgent is running and listening for footprints...")

    @on_event("finding_myself.footprint.captured")
    async def handle_footprint(self, context: EventContext):
        footprint = context.incoming_event.payload.get("footprint", {})
        content = footprint.get("content", "")
        print(f"Profiler: Analyzing footprint - {content[:50]}...")

        # Use LLM to analyze the footprint
        try:
            trajectory = await self.run_agent(
                context=context,
                instruction=f"""Perform a growth analysis on the following footprint: '{content}'.
                1. Identify the core activity.
                2. Extract 2-3 key skills or traits involved.
                3. Propose a short growth insight (1 sentence).
                Return your analysis in a structured way."""
            )

            # Find the final response from the agent
            analysis_text = ""
            for action in trajectory.actions:
                if action.payload and action.payload.get("response"):
                    analysis_text = action.payload["response"]
                    break
            
            if not analysis_text:
                analysis_text = "Analysis completed, but no detailed summary was generated."

            # Generate insight event
            insight = {
                "original_content": content,
                "analysis": analysis_text,
                "timestamp": context.incoming_event.timestamp
            }
            
            event = Event(
                event_name="finding_myself.insight.generated",
                payload={"insight": insight}
            )
            await self.send_event(event)
            print(f"Profiler: Insight generated and shared with the network.")

        except Exception as e:
            logger.error(f"Error during profiling: {e}")

async def main():
    import argparse
    parser = argparse.ArgumentParser(description="Profiler Agent")
    parser.add_argument("--host", default="localhost", help="Network host")
    parser.add_argument("--port", type=int, default=8700, help="Network port")
    args = parser.parse_args()

    agent = ProfilerAgent()
    try:
        await agent.async_start(network_host=args.host, network_port=args.port)
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down Profiler...")
    finally:
        await agent.async_stop()

if __name__ == "__main__":
    asyncio.run(main())
