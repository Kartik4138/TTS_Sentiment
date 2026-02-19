import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()

client = ElevenLabs(
    api_key=os.getenv("ELEVENLABS_API_KEY")
)

voices = client.voices.get_all()
for v in voices.voices:
    print(v.name, "|", v.voice_id, "|", v.category)

def generate_audio_chunk(text: str, settings: dict, filename: str):

    pitch_percent = (settings["pitch"] - 1.0) * 100

    processed_text = text

    if settings["pause"] > 0:
        processed_text = processed_text.replace(
            ".", f". <break time='{settings['pause']}ms'/>"
        )

    ssml_text = f"""
<speak>
    <prosody rate="{settings['pace']}" pitch="{pitch_percent}%" volume="{settings['volume']}">
        {processed_text}
    </prosody>
</speak>
""".strip()

    audio_stream = client.text_to_speech.convert(
        voice_id="pFZP5JQG7iQjIQuC4Bku",
        model_id="eleven_multilingual_v2",
        text=ssml_text,
        voice_settings={
            "stability": settings["stability"],
            "similarity_boost": settings["similarity_boost"],
            "style": settings["style"]
        }
    )

    with open(filename, "wb") as f:
        for chunk in audio_stream:
            f.write(chunk)
