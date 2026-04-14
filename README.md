# Modular Voice Interaction Framework

**Transform your digital interactions with your customized voice agent🎙️🤖**

This project is an advanced Modular Voice Framework that integrates Text-to-Speech (TTS) and Speech-to-Text (STT) capabilities, allowing users to communicate directly with the bot and receive vocal responses. The system can utilize various plugins to fulfill user requests, including scheduling, managing contacts, emails, and performing lookups.

## Features

- **Speech-to-Text (STT)**: Convert spoken language into written text.
- **Text-to-Speech (TTS)**: Generate vocal responses from text input.
- **Vocal Interaction**: Engage in natural conversations with the dialogue handler.
- **Plugin Integration**: Utilize built-in plugins for scheduling, contact handling, email composition, web searching, and personal knowledge base access.

### Available Plugins

- **SchedulerPlugin**: Book events with event name, date/time, and optional description.
- **AddPersonPlugin**: Add new profiles with name, phone number, and optional email address.
- **GetPersonPlugin**: Retrieve profile information by searching with realistic names.
- **MsgSenderPlugin**: Send emails via standard gateways.
- **WebLookupPlugin**: Perform online lookups.
- **PersonalKBPlugin**: Access saved documents and index information from the ops endpoints.

## How to Run

### Prerequisites

- Python 3.9+
- Relevant API credentials for scheduling, profiles, and emails.
- Text-to-Speech and Speech-to-text API keys.
- Search API keys.
- Language Model API keys.

### Setup

1. **Install the required packages:**

```sh
pip install -r requirements.txt
```

2. **Set up environment variables:**

Create a `.env` file in the root directory.

### Running the Application

1. **Start a conversation:**

```sh
python run_app.py
```
# context-aware-voice-agent
