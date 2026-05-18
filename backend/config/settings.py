"""WAR ROOM — Application Settings."""

import os
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # GCP
    gcp_project_id: str = "war-room-dev"
    google_application_credentials: str = ""

    # OpenAI
    openai_api_key: str = ""
    openai_base_url: str = "https://api.openai.com/v1"
    openai_agent_model: str = "gpt-4o-mini"
    openai_scenario_model: str = "gpt-4o-mini"
    openai_fast_model: str = "gpt-4o-mini"
    openai_vision_model: str = "gpt-4o-mini"

    # Firestore
    firestore_emulator_host: str = ""

    # FastAPI
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = True

    # Pub/Sub
    pubsub_emulator_host: str = ""
    pubsub_topic: str = "war-room-events"

    # Voice backend:
    # - "livekit_speechmatics": Speechmatics STT/TTS via LiveKit Agents
    voice_backend: str = "livekit_speechmatics"
    single_agent_voice_mode: bool = False
    single_agent_voice_target: str = ""

    # Speechmatics voice settings
    speechmatics_api_key: str = ""
    speechmatics_default_voice: str = "sarah"
    speechmatics_language: str = "en"
    speechmatics_turn_detection_mode: str = "SMART_TURN"

    # LiveKit (server API)
    livekit_url: str = ""
    livekit_api_key: str = ""
    livekit_api_secret: str = ""

    # Session config
    max_agents_per_session: int = 5
    session_timeout_minutes: int = 45
    escalation_score_penalty: int = -8

    # Environment: "development" or "production"
    environment: str = "development"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

    # Compatibility aliases for older internal code paths that have not been
    # fully renamed yet. These mirror the submission stack.
    @property
    def nova_api_key(self) -> str:
        return self.openai_api_key

    @property
    def nova_base_url(self) -> str:
        return self.openai_base_url

    @property
    def nova_scenario_model(self) -> str:
        return self.openai_scenario_model

    @property
    def nova_agent_model(self) -> str:
        return self.openai_agent_model

    @property
    def nova_fast_model(self) -> str:
        return self.openai_fast_model

    @property
    def nova_vision_model(self) -> str:
        return self.openai_vision_model

    @property
    def google_api_key(self) -> str:
        return ""

    @property
    def gemini_agent_model(self) -> str:
        return self.openai_agent_model

    @property
    def gemini_scenario_model(self) -> str:
        return self.openai_scenario_model

    @property
    def gemini_fast_model(self) -> str:
        return self.openai_fast_model

    @property
    def gemini_vision_model(self) -> str:
        return self.openai_vision_model

    @property
    def gemini_realtime_model(self) -> str:
        return ""

    @property
    def aws_access_key_id(self) -> str:
        return ""

    @property
    def aws_secret_access_key(self) -> str:
        return ""

    @property
    def aws_region(self) -> str:
        return ""

    @property
    def nova_sonic_voice(self) -> str:
        return self.speechmatics_default_voice

    @property
    def nova_sonic_turn_detection(self) -> str:
        return self.speechmatics_turn_detection_mode


@lru_cache()
def get_settings() -> Settings:
    """Cached settings singleton."""
    s = Settings()
    if s.google_application_credentials:
        os.environ.setdefault(
            "GOOGLE_APPLICATION_CREDENTIALS", s.google_application_credentials
        )
    return s
