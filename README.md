AI Voice Assistant 

A real-time voice-based AI assistant built using livekit Agents and Google's Gemini Realtime API. 
The assistant listens, responds and also checks in for when the user goes quiet. 
All of which is done through natural voice conversation, no text interface. 

What it does: 
- it joins the liveKit room and listens to the user visa audio 
- uses Gemini's native audio model to handel the speech-to-text, reasoning and text-to-speech in a sinlg emodel call. (no separate STT/TTS pipelines are used)
- it detects when the user starts to speak using silero VAD 
- its behaviour is set to greet the suer first and also in a witty way 
- if the user goes quiet ("away"), it checks in 3 times before ending the session 
 behaviour is again described to keep the answers short, concise and a little funny. 

Tech used: 
LiveKit Agents- i used the livekits playground to run and test the system 
Google Gemini Realtime API - (gemini-2.5-flash-native-audio-preview)
Silero VAD - used this for voice activity detection 
python-dotenv - environment variables/API key management 
asyncio - async event handling to check for check-in/away logic 

What i learnt from this project: 
Async and event-driven programming 
Integrating a real-time multimodal API 
managing conversational states 
clean separation of configuration from code 


Setup: 
1. clone the repo 
2. install the dependencie 
3. create a .env file in the project root with your Gemini API key 
4. run the agent 

Roadmap/future prospects: 
- I plan on further improving this by adding a Google Calendar API tool-calling, to let the assistant add tasks to a calendar 
- possible future additions: custom persona/ voice name and additional tool integrations. 

notes; 
My goal with this project was to first hand learn the practical understanding of async programming, 
real-time API integ and event-driven design.

Known limitation: 
while testing the check-in loop i noticed that it is cancelled based on VAD ("speaking") state alone and 
not on confirmed speech from the user. This caused a false cancellation, (caused becaused of micbump or background noise)
A more robust version would cancel only on a confirmed user transcript rather than the VADs activity.
   -noted here as deliberate v1 scope decision, not an oversight. 

