import asyncio
from core.bot_logic.bot import Bot
from core.plugins.calendar.scheduler_plugin import SchedulerPlugin
from core.plugins.contacts import AddPersonPlugin, GetPersonPlugin
from core.plugins.emails.msg_sender_plugin import MsgSenderPlugin
from core.plugins.search import WebLookupPlugin, PersonalKBPlugin
from core.audio_handlers.dialogue_handler import DialogueHandler
from core.instructions.bot_instruction import bot_instruction
from dotenv import load_dotenv

load_dotenv()

# Choose any model with LiteLLM
model = "groq/llama3-70b-8192"
# model = "groq/llama-3.1-70b-versatile"
# model = "gemini/gemini-1.5-pro"

# agent tools
tools_list = [
    SchedulerPlugin,
    AddPersonPlugin,
    GetPersonPlugin,
    MsgSenderPlugin,
    WebLookupPlugin,
    # PersonalKBPlugin
]

# Initiate the sale agent
bot = Bot("Assistant Bot", model, tools_list, system_prompt=bot_instruction)

if __name__ == "__main__":
    manager = DialogueHandler(bot)
    asyncio.run(manager.main())