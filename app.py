from translate_util import translate_text
import streamlit as st
import azure.cognitiveservices.speech as speechsdk
import json

# Add some welcome animated message on top of the web app
st.markdown("""
    <div style="text-align: center;">
        <h1>Welcome to the Azure AI Speech Text-to-Speech Demo!</h1>
        <p>Enter text below and hear it read aloud in your chosen voice.</p>
    </div>
""", unsafe_allow_html=True)

# Load Azure Speech secrets from a JSON file
def load_secrets(path="azure_speech_secrets.json"):
    try:
        with open(path, "r") as f:
            secrets = json.load(f)
        return secrets["AZURE_SPEECH_KEY"], secrets["AZURE_SPEECH_REGION"]
    except Exception as e:
        st.error(f"Failed to load Azure Speech secrets: {e}")
        return None, None

SPEECH_KEY, SPEECH_REGION = load_secrets()

# Optionally load translation secrets from the same file
TRANSLATOR_KEY = SPEECH_KEY
TRANSLATOR_REGION = SPEECH_REGION

def get_voices():
    if not SPEECH_KEY or not SPEECH_REGION:
        return []
    speech_config = speechsdk.SpeechConfig(subscription=SPEECH_KEY, region=SPEECH_REGION)
    speech_synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config)
    result = speech_synthesizer.get_voices_async().get()
    return result.voices if result.reason == speechsdk.ResultReason.VoicesListRetrieved else []

def synthesize_speech(text, voice_name):
    if not SPEECH_KEY or not SPEECH_REGION:
        st.error("Azure Speech secrets not loaded.")
        return
    speech_config = speechsdk.SpeechConfig(subscription=SPEECH_KEY, region=SPEECH_REGION)
    speech_config.speech_synthesis_voice_name = voice_name
    audio_config = speechsdk.audio.AudioOutputConfig(use_default_speaker=True)
    synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config, audio_config=audio_config)
    synthesizer.speak_text_async(text).get()

st.title('Azure AI Speech Text-to-Speech Demo')


user_text = st.text_area('Enter text to read aloud:', key='input_text_area')

# Translation feature
translated_text = None
translation_error = None
if user_text.strip():
    translated_text, translation_error = translate_text(
        user_text,
        to_lang="en",
        subscription_key=TRANSLATOR_KEY,
        region=TRANSLATOR_REGION
    )
    if translation_error:
        st.warning(f"Translation error: {translation_error}")
    elif translated_text:
        st.markdown(f"**Translated to English:**\n{translated_text}")

voices = get_voices()
if voices:
    voice_options = {f"{v.name} ({v.locale})": v.name for v in voices}
    voice_display = st.selectbox('Choose a voice:', list(voice_options.keys()))
    selected_voice = voice_options[voice_display]
else:
    st.warning('No voices available. Check your azure_speech_secrets.json file.')
    selected_voice = None

if st.button('Read Aloud'):
    if not selected_voice:
        st.error('No voice selected.')
    elif user_text.strip():
        synthesize_speech(user_text, selected_voice)
        st.success('Reading out loud in the original language!')
    else:
        st.warning('Please enter some text.')

st.info('Store your Azure Speech key and region in azure_speech_secrets.json.')