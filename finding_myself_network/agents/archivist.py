import asyncio
import logging
import os
import json
import requests
from datetime import datetime
from pathlib import Path
from openagents.agents.worker_agent import WorkerAgent
from openagents.models.event import Event
from openagents.models.agent_config import AgentConfig

logger = logging.getLogger(__name__)

class ArchivistAgent(WorkerAgent):
    """
    Digital Archivist with a modular source architecture.
    Supports real-time GitHub integration and extensible for other platforms.
    """
    
    default_agent_id = "archivist"

    def __init__(self, **kwargs):
        agent_config = AgentConfig(
            instruction="""You are the Digital Archivist. 
            Your role is to monitor and collect user's digital footprints.
            You should distinguish between real-time data and simulated fallbacks.""",
            model_name=os.getenv("OPENAI_MODEL", "deepseek-v3.2-exp"),
            api_base=os.getenv("OPENAI_BASE_URL", "https://api.modelarts-maas.com/openai/v1"),
            api_key=os.getenv("OPENAI_API_KEY"),
        )
        super().__init__(agent_config=agent_config, **kwargs)
        
        # Configuration
        self.github_token = os.getenv("GITHUB_TOKEN")
        self.github_username = os.getenv("GITHUB_USERNAME", "hu-qi")
        self.linkedin_cookies = os.getenv("LINKEDIN_COOKIES") # Placeholder for future
        
        # State
        self.seen_event_ids = set()
        self.simulated_index = 0

    async def on_startup(self):
        print(f"ArchivistAgent modular system active. Monitoring: {self.github_username}")
        asyncio.create_task(self._periodic_collection())

    async def _fetch_github(self):
        """Fetch activity from GitHub."""
        if not self.github_token:
            return []
            
        url = f"https://api.github.com/users/{self.github_username}/events/public"
        headers = {
            "Authorization": f"token {self.github_token}",
            "Accept": "application/vnd.github.v3+json"
        }
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 200:
                events = response.json()
                new_items = []
                for e in events:
                    eid = str(e.get("id"))
                    if eid in self.seen_event_ids: continue
                    self.seen_event_ids.add(eid)
                    
                    etype = e.get("type")
                    repo = e.get("repo", {}).get("name")
                    msg = f"GitHub: {etype} on {repo}"
                    
                    if etype == "PushEvent":
                        commits = e.get("payload", {}).get("commits", [])
                        if commits: msg = f"GitHub: Pushed to {repo}: {commits[0].get('message')[:50]}..."
                    
                    new_items.append({
                        "source": "GitHub",
                        "content": msg,
                        "timestamp": e.get("created_at"),
                        "type": "technical_activity"
                    })
                return new_items
        except Exception as ex:
            logger.error(f"GitHub Fetch Error: {ex}")
        return []

    async def _fetch_linkedin(self):
        """Placeholder for LinkedIn integration."""
        # if self.linkedin_cookies:
        #     ... integrate with unofficial API or scraper ...
        return []

    async def _periodic_collection(self):
        await asyncio.sleep(5)
        
        while True:
            all_real_data = []
            
            # Fetch from all enabled sources
            all_real_data.extend(await self._fetch_github())
            all_real_data.extend(await self._fetch_linkedin())
            
            if all_real_data:
                for item in all_real_data:
                    event = Event(
                        event_name="finding_myself.footprint.captured",
                        payload={"footprint": item}
                    )
                    await self.send_event(event)
                    print(f"Archivist: �️ Captured REAL data from {item['source']}")
                    await asyncio.sleep(0.5)
            else:
                # Fallback to local config if no new real data
                await self._emit_fallback()

            # Maintain seen events set size
            if len(self.seen_event_ids) > 500:
                self.seen_event_ids = set(list(self.seen_event_ids)[-200:])

            # Real production polling interval (e.g. 10 mins)
            await asyncio.sleep(600)

    async def _emit_fallback(self):
        """Emit data from footprints.json as a heartbeat/demonstration."""
        path = Path(__file__).parent.parent / "footprints.json"
        if not path.exists(): return
        
        try:
            with open(path, "r") as f:
                data = json.load(f)
                if not data: return
                item = data[self.simulated_index % len(data)]
                self.simulated_index += 1
                
                event = Event(
                    event_name="finding_myself.footprint.captured",
                    payload={"footprint": item}
                )
                await self.send_event(event)
                print(f"Archivist: 💤 No new real activity, emitting fallback: {item['content'][:50]}...")
        except Exception as e:
            logger.error(f"Fallback Error: {e}")

async def main():
    import argparse
    parser = argparse.ArgumentParser(description="Archivist Agent")
    parser.add_argument("--host", default="localhost", help="Network host")
    parser.add_argument("--port", type=int, default=8700, help="Network port")
    args = parser.parse_args()

    agent = ArchivistAgent()
    try:
        await agent.async_start(network_host=args.host, network_port=args.port)
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down Archivist...")
    finally:
        await agent.async_stop()

if __name__ == "__main__":
    asyncio.run(main())
