# Azure AI Speech Streamlit Demo

This app lets you input text, select a voice from Azure AI Speech, and reads the text out loud.

## Setup
1. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```

2. Update `azure_speech_secrets.json` with your own Azure Speech credentials:
   - Replace `YOUR_AZURE_SPEECH_KEY` with your Azure Speech key
   - Replace `YOUR_AZURE_SPEECH_REGION` with your Azure Speech region

   Example:
   ```json
   {
     "AZURE_SPEECH_KEY": "YOUR_AZURE_SPEECH_KEY",
     "AZURE_SPEECH_REGION": "YOUR_AZURE_SPEECH_REGION"
   }
   ```

## Run the app
```sh
streamlit run app.py
```

## Features
- Input any text
- Select from available Azure voices
- Hear your text spoken aloud