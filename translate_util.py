import requests

def translate_text(text, to_lang="en", subscription_key=None, region=None):
    if not subscription_key or not region:
        return None, "Translation key/region missing."
    endpoint = "https://api.cognitive.microsofttranslator.com/translate?api-version=3.0"
    params = f"&to={to_lang}"
    headers = {
        'Ocp-Apim-Subscription-Key': subscription_key or 'YOUR_TRANSLATOR_KEY',
        'Ocp-Apim-Subscription-Region': region or 'YOUR_TRANSLATOR_REGION',
        'Content-type': 'application/json',
    }
    body = [{ 'text': text }]
    try:
        response = requests.post(endpoint + params, headers=headers, json=body)
        response.raise_for_status()
        result = response.json()
        return result[0]['translations'][0]['text'], None
    except Exception as e:
        return None, str(e)
