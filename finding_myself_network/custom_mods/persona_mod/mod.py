import logging
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from openagents.core.base_mod import BaseMod, mod_event_handler
from openagents.models.messages import Event
from openagents.models.event_response import EventResponse

logger = logging.getLogger(__name__)

class PersonaMod(BaseMod):
    """A mod for managing psychological personas of agents."""

    def __init__(self, mod_name: str = "finding_myself.custom_mods.persona"):
        super().__init__(mod_name)
        self._personas = {}

    def initialize(self) -> bool:
        persona_path = Path(__file__).parent.parent / "personas.yaml"
        if persona_path.exists():
            try:
                with open(persona_path, "r", encoding="utf-8") as f:
                    self._personas = yaml.safe_load(f)
                logger.info(f"Loaded personas from {persona_path}")
            except Exception as e:
                logger.error(f"Failed to load personas.yaml: {e}")
                self._load_defaults()
        else:
            logger.warning("personas.yaml not found, using defaults.")
            self._load_defaults()
        return True

    def _load_defaults(self):
        self._personas = {
            "reflective_guide": {
                "name": "Reflective Guide",
                "traits": ["Empathetic", "Inquisitive", "Calm"],
                "instruction_suffix": "Speak like a wise, empathetic mentor who uses Socratic questioning to help the user uncover their own insights."
            },
            "growth_profiler": {
                "name": "Growth Profiler",
                "traits": ["Analytical", "Objective", "Observant"],
                "instruction_suffix": "Your tone is professional and insightful. You focus on data-driven observations about the user's progress."
            },
            "digital_archivist": {
                "name": "Digital Archivist",
                "traits": ["Precise", "Efficient", "Organized"],
                "instruction_suffix": "Focus on the facts and data points. You are the silent librarian of the user's digital life."
            }
        }

    @mod_event_handler("finding_myself.persona.get")
    async def handle_get_persona(self, event: Event) -> Optional[EventResponse]:
        persona_id = event.payload.get("persona_id")
        persona = self._personas.get(persona_id)
        if persona:
            return EventResponse(status="success", payload={"persona": persona})
        return EventResponse(status="error", message="Persona not found")
