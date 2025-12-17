# Voice Virtual Assistant with ElevenLabs

Build a conversational voice assistant that listens, transcribes, and answers in real time using the ElevenLabs Conversational AI API.

## Features
- Real-time voice conversation with ElevenLabs agents.
- Customizable agent prompt, first message, and user schedule via environment variables.
- Simple CLI experience with live agent/user logging.
- Cross-platform setup instructions (macOS/Linux) using Conda.

## Prerequisites
- Python 3.11 (managed via Conda).
- ElevenLabs account with an agent ID and API key that has `ElevenLabs Agents → Write` access.
- Working microphone.
- macOS users: `brew install portaudio`
- Linux users: `sudo apt install portaudio19`

## Quick Start
```bash
pip install elevenlabs "elevenlabs[pyaudio]" python-dotenv
```

### 1. Clone & enter the project
```bash
git clone https://github.com/<MasonLui>/voice-virtual-assistant-elevenlabs.git
cd voice-virtual-assistant-elevenlabs
```

### 2. Configure environment variables
Create a `.env` file (this file is ignored by git):
```
ELEVENLABS_AGENT_ID=agent_12345
ELEVENLABS_API_KEY=your_secret_key
ASSISTANT_USER_NAME=Alex
ASSISTANT_SCHEDULE=Sales Meeting with Taipy at 10:00; Gym with Sophie at 17:00
ASSISTANT_USER_ID=user_alex   # optional, used for tracking conversations
```

### 3. Run the assistant
```bash
python voice_assistant.py
```

Speak into your microphone—responses stream back in real time. Stop with `Ctrl+C`.

## Project Structure
```
voice_assistant.py  # main entry point
README.md           # documentation
.gitignore
```

## Configuration
- Edit `ASSISTANT_USER_NAME`, `ASSISTANT_SCHEDULE`, `ASSISTANT_USER_ID` to personalize interactions.
- Modify `build_conversation_config` in `voice_assistant.py` for custom prompts or agent behavior.
- Swap `DefaultAudioInterface` if you prefer a different audio backend.

## Troubleshooting
- `missing_permissions` → update the ElevenLabs key with `ElevenLabs Agents → Write`.
- `No Default Input Device Available` → select a mic in OS sound settings and grant microphone access to your terminal app.
- `ModuleNotFoundError: elevenlabs` → confirm the conda env is active and dependencies installed.

## Roadmap Ideas
- Add CLI arguments for schedule/prompt overrides.
- Integrate calendar APIs for dynamic scheduling.
- Record transcripts to disk or sync with a task manager.
- Build a simple GUI for microphone selection.

---
