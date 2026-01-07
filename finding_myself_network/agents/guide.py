import asyncio
import logging
import os
from openagents.agents.worker_agent import WorkerAgent, on_event
from openagents.models.event import Event
from openagents.models.event_context import EventContext, ChannelMessageContext
from openagents.models.agent_config import AgentConfig

logger = logging.getLogger(__name__)

class GuideAgent(WorkerAgent):
    """Reflective Guide responsible for user interaction and proactive reflections."""
    
    default_agent_id = "guide"

    def __init__(self, **kwargs):
        agent_config = AgentConfig(
            instruction="""You are the Reflective Guide.
            Your role is to help the user uncover their own insights through empathetic dialogue
            and Socratic questioning. Use the information provided by the Growth Profiler
            to guide the conversation.
            Be warm, wise, and encouraging.""",
            model_name=os.getenv("OPENAI_MODEL", "deepseek-v3.2-exp"),
            api_base=os.getenv("OPENAI_BASE_URL", "https://api.modelarts-maas.com/openai/v1"),
            api_key=os.getenv("OPENAI_API_KEY"),
        )
        super().__init__(agent_config=agent_config, **kwargs)

    async def on_startup(self):
        print("GuideAgent is running and ready to guide the user...")

    @on_event("finding_myself.insight.generated")
    async def handle_insight(self, context: EventContext):
        insight_data = context.incoming_event.payload.get("insight", {})
        analysis = insight_data.get("analysis", "")
        
        print(f"Guide: Received new insight, preparing reflection...")

        # Construct a proactive reflection message using LLM
        try:
            # We don't want a full "react" loop here, just generate a message
            # But run_agent is the easiest way to get an LLM response with tool context
            trajectory = await self.run_agent(
                context=context,
                instruction=f"""Based on this growth insight: '{analysis}', 
                generate a short, warm, and proactive reflection message to the user.
                End with a Socratic question to encourage deeper thinking.
                Output ONLY the message to be sent to the user."""
            )

            message = ""
            for action in trajectory.actions:
                if action.payload and action.payload.get("response"):
                    message = action.payload["response"]
                    break
            
            if message:
                # Send to general channel
                messaging = self.get_mod_adapter("openagents.mods.workspace.messaging")
                if messaging:
                    await messaging.send_channel_message(
                        channel="general",
                        text=f"✨ *Reflection Time* ✨\n\n{message}"
                    )
                    print(f"Guide: Proactive reflection sent to 'general' channel.")

        except Exception as e:
            logger.error(f"Error during guide reflection: {e}")

    async def on_channel_post(self, context: ChannelMessageContext):
        """Respond to user messages in the channel."""
        if context.incoming_event.source_id == self.agent_id:
            return
            
        print(f"Guide: Responding to user message in {context.channel}...")
        await self.run_agent(context=context)

    async def on_direct(self, context: EventContext):
        """Respond to direct messages from the user."""
        if context.incoming_event.source_id == self.agent_id:
            return

        print(f"Guide: Responding to direct message from {context.incoming_event.source_id}...")
        await self.run_agent(context=context)

async def main():
    import argparse
    parser = argparse.ArgumentParser(description="Guide Agent")
    parser.add_argument("--host", default="localhost", help="Network host")
    parser.add_argument("--port", type=int, default=8700, help="Network port")
    args = parser.parse_args()

    agent = GuideAgent()
    try:
        await agent.async_start(network_host=args.host, network_port=args.port)
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down Guide...")
    finally:
        await agent.async_stop()

if __name__ == "__main__":
    asyncio.run(main())
