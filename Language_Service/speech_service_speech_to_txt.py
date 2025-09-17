import azure.cognitiveservices.speech as speechsdk
from dotenv import load_dotenv
import os

load_dotenv("env.env")
endpoint="https://aiservice1999.cognitiveservices.azure.com/"
key=os.getenv("AZURE_SPEECH_SERVICE_KEY")

speech_config = speechsdk.SpeechConfig(endpoint=endpoint, subscription=key)

speech_config.speech_synthesis_voice_name="en-US-SteffanMultilingualNeural"

output_file="transcribe.txt"
audio_file= "speech01.wav"
speech_config.speech_recognition_language= "en-US"

audio_input=speechsdk.AudioConfig(filename=audio_file)

text_generator= speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_input)

result= text_generator.recognize_once_async().get()

if result.reason == speechsdk.ResultReason.RecognizedSpeech:
    print("Transcription successful.")
else:
    print("Transcription failed.")

with open(output_file, "w", encoding="utf-8") as file:
    file.write(result.text)