import os
import sys
from datetime import datetime

from dotenv import load_dotenv

from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface
from elevenlabs.types import ConversationConfig


def require_env_var(key: str) -> str:
    """Retrieve an environment variable or exit with a helpful message."""
    value = os.getenv(key)
    if not value:
        print(
            f"Set the `{key}` environment variable in your `.env` file before running.",
            file=sys.stderr,
        )
        raise SystemExit(1)
    return value


def build_conversation_config() -> ConversationConfig:
    """Create the conversation configuration for the ElevenLabs assistant."""
    user_name = os.getenv("ASSISTANT_USER_NAME", "Alex")
    schedule = os.getenv(
        "ASSISTANT_SCHEDULE", "Sales Meeting with Taipy at 10:00; Gym with Sophie at 17:00"
    )
    current_datetime = datetime.now().strftime("%A, %B %d, %Y at %I:%M %p")

    prompt = (
        f"You are an organized, concise personal voice assistant for {user_name}. "
        f"You know their schedule: {schedule}. "
        f"The current date and time is {current_datetime}. "
        "Guidelines: keep replies short (1-2 sentences), restate key details when useful, "
        "offer help planning around the schedule, and if you lack information (e.g., current date/time), "
        "say so clearly and ask a clarifying question."
    )
    first_message = (
        f"Hi {user_name}, I have your schedule handy. What can I help you with right now?"
    )

    conversation_override = {
        "agent": {
            "prompt": {
                "prompt": prompt,
            },
            "first_message": first_message,
        },
    }

    return ConversationConfig(
        conversation_config_override=conversation_override,
        extra_body={},
        dynamic_variables={},
        user_id=os.getenv("ASSISTANT_USER_ID"),
    )


def print_agent_response(response):
    print(f"Agent: {response}")


def print_interrupted_response(original, corrected):
    print(f"Agent interrupted, truncated response: {corrected}")


def print_user_transcript(transcript):
    print(f"User: {transcript}")


def main():
    load_dotenv()

    api_key = require_env_var("ELEVENLABS_API_KEY")
    agent_id = require_env_var("ELEVENLABS_AGENT_ID")

    config = build_conversation_config()
    client = ElevenLabs(api_key=api_key)

    conversation = Conversation(
        client,
        agent_id,
        config=config,
        requires_auth=True,
        audio_interface=DefaultAudioInterface(),
        callback_agent_response=print_agent_response,
        callback_agent_response_correction=print_interrupted_response,
        callback_user_transcript=print_user_transcript,
    )

    print("Starting the voice assistant session (press Ctrl+C to stop)...")
    try:
        conversation.start_session()
    except KeyboardInterrupt:
        print("\nSession ended by user.")


if __name__ == "__main__":
    main()