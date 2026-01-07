import logging
import json
from pathlib import Path
from typing import Dict, Any, Optional
from cryptography.fernet import Fernet

from openagents.core.base_mod import BaseMod, mod_event_handler
from openagents.models.messages import Event
from openagents.models.event_response import EventResponse

logger = logging.getLogger(__name__)

class MemoryVaultMod(BaseMod):
    """A mod for encrypted storage of user history and footprints."""

    def __init__(self, mod_name: str = "finding_myself.custom_mods.memory_vault"):
        super().__init__(mod_name)
        self._key = None
        self._fernet = None
        self._storage_file = None

    def initialize(self) -> bool:
        storage_path = self.get_storage_path()
        storage_path.mkdir(parents=True, exist_ok=True)
        
        self._storage_file = storage_path / "vault.json.enc"
        key_file = storage_path / "vault.key"
        
        if key_file.exists():
            self._key = key_file.read_bytes()
        else:
            self._key = Fernet.generate_key()
            key_file.write_bytes(self._key)
            
        self._fernet = Fernet(self._key)
        logger.info(f"MemoryVaultMod initialized at {self._storage_file}")
        return True

    def _encrypt(self, data: str) -> bytes:
        return self._fernet.encrypt(data.encode())

    def _decrypt(self, token: bytes) -> str:
        return self._fernet.decrypt(token).decode()

    @mod_event_handler("finding_myself.vault.store")
    async def handle_store(self, event: Event) -> Optional[EventResponse]:
        """Store data in the vault."""
        data = event.payload.get("data")
        key = event.payload.get("key")
        
        if not data or not key:
            return EventResponse(status="error", message="Missing data or key")
            
        vault = self._load_vault()
        vault[key] = data
        self._save_vault(vault)
        
        return EventResponse(status="success", message=f"Stored data for {key}")

    @mod_event_handler("finding_myself.vault.retrieve")
    async def handle_retrieve(self, event: Event) -> Optional[EventResponse]:
        """Retrieve data from the vault."""
        key = event.payload.get("key")
        
        if not key:
            return EventResponse(status="error", message="Missing key")
            
        vault = self._load_vault()
        data = vault.get(key)
        
        return EventResponse(status="success", payload={"data": data})

    def _load_vault(self) -> Dict[str, Any]:
        if not self._storage_file.exists():
            return {}
        try:
            encrypted_data = self._storage_file.read_bytes()
            if not encrypted_data:
                return {}
            decrypted_data = self._decrypt(encrypted_data)
            return json.loads(decrypted_data)
        except Exception as e:
            logger.error(f"Failed to load vault: {e}")
            return {}

    def _save_vault(self, vault: Dict[str, Any]):
        try:
            data_str = json.dumps(vault)
            encrypted_data = self._encrypt(data_str)
            self._storage_file.write_bytes(encrypted_data)
        except Exception as e:
            logger.error(f"Failed to save vault: {e}")
