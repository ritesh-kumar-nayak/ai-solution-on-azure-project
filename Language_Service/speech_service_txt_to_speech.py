import azure.cognitiveservices.speech as speechsdk
from dotenv import load_dotenv
import os

load_dotenv("env.env")
endpoint="https://aiservice1999.cognitiveservices.azure.com/"
key=os.getenv("AZURE_SPEECH_SERVICE_KEY")

speech_config = speechsdk.SpeechConfig(endpoint=endpoint, subscription=key)

speech_config.speech_synthesis_voice_name="en-US-SteffanMultilingualNeural"
input_text="Retrieval-Augmented Generation (RAG) is a technique where an LLM is connected to an external knowledge source (like a database, search index, or document store). Instead of relying only on its pre-trained memory, the model retrieves relevant information first and then generates an answer using both the retrieved data and its language skills. This approach helps the model provide more accurate and context-aware responses, especially for specific or up-to-date information that it might not have seen during training."

output_file="speech01.wav"
audio_output=speechsdk.audio.AudioConfig(filename=output_file)

speech_generator= speechsdk.SpeechSynthesizer(speech_config=speech_config, audio_config=audio_output)

result= speech_generator.speak_text_async(input_text).get()

if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
    print("Speech synthesized successfully.")
else:
    print("Speech synthesis failed.")