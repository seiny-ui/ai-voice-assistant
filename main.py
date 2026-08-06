
from dotenv import load_dotenv

load_dotenv() # loads the Google API key from .env to the environment
from livekit.agents import AutoSubscribe, JobContext, cli, WorkerOptions
# Autosubscribe: controls whether the agent listens to audio, video or both
# jobcontext: means the specific room/session this agents instance is connected to
# workeroprtions config passed to the CLI runner
# cli: livekits command-line runner that starts and manages the agent process
from livekit.agents.voice import Agent, AgentSession
# agent: reps the personality of your assistant, and the
# agent session: is the engine that runs the conversations.
from livekit.plugins import google, silero
# google: gives you access to the voice model in real time,
# silero detector: for detection of when you start and stop talking
import asyncio

async def entrypoint(ctx: JobContext):
    #called automatically by livekit whenever a new session starts
    # join the room, audio only (ignores video)
    await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)

   # set up the conversation engine: Gemini = brain, silero = voice detection
    # and a timeout for when the user goes silent for 12.5s, marks the user as "away"
    session = AgentSession(
        llm = google.beta.realtime.RealtimeModel(
        model="gemini-2.5-flash-native-audio-preview-09-2025",
         ),
        vad=silero.VAD.load(),
        user_away_timeout=12.5,
    )
#Define the assistants behaviour
    agent = Agent(
        instructions=(
        "You are a voice assistant. Your interface with users will be voice."
        "Use short and concise responses but make them funny and witty, and avoid unpronouncable punctuation. if you dont know anything, say so and dont make your own answers"
        )
    )

#start conversation and the assistant is set to speak first
    await session.start(agent=agent, room=ctx.room)
    await session.generate_reply(instructions= "Greet the user by saying a funny quote and tell them you are there to help.")

    check_in_task = None

    async def check_in_loop():
        try:
            #if the user goes quiet, it check in upto 3 times before ending the session
            for attempt in range(3):
                await session.generate_reply(instructions="Ask if the user still needs help.")
                await asyncio.sleep(10)
            await session.shutdown()
        except asyncio.CancelledError:
            #Expected when the user becomes active again and the task gets cancelled
            pass
    @session.on("user_state_changed")
    def handle_user_state_change(event):
        nonlocal check_in_task
        if event.new_state == "away":
            check_in_task = asyncio.create_task(check_in_loop())
        else:
            if check_in_task:
                check_in_task.cancel()
if __name__ == "__main__":
    # only runs when this file is executed directly
    # Starts livekits CLI runner, which calls the entrypoint() when a new session begins
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))



