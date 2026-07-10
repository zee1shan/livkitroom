from livekit.agents import cli,WorkerOptions,JobContext,AgentSession,Agent
from dotenv import load_dotenv
from groq import Groq
from livekit.plugins import openai
import os
load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))

class Assistnt(Agent):
    def __init__(self):
        super().__init__(
            instructions="you are a help full ai asistnet"
        )





async def entrypoint(ctx:JobContext):
    print("agent recievd a  job")
    await ctx.connect()
    print(f"agent joined the room:{ctx.room.name}")
    # part=await ctx.wait_for_participant()
    # print("userjoined the room",part.identity)
    # session=AgentSession(
    #     # stt=openai.STT(),
    #     llm=openai.LLM(
    #         model="groq/llama-3.3-70b-versatile"
    #     ),
    #     # tts=openai.TTS()
    # )
    # await session.start(
    #     room=ctx.room,
    #     agent=Assistnt()
    # )
    # await session.generate_reply(
    #     instructions="introduce yourself in one shortsntence"
    # )

if(__name__=="__main__"):
    cli.run_app(
        WorkerOptions(
            entrypoint_fnc=entrypoint
        )
    )