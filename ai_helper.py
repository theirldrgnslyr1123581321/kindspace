# ai_helper.py
# This file talks to the AI. I use a company called Groq, which runs the AI models for me.
# All parts of my app use it: the message checker, the game, the chat and the Slang Decoder.
#
# Why Groq and not Google's Gemini? I read the rules of both. Gemini's rules say it can't be
# used in apps that people under 18 are likely to use. Anyone can use Second Thought, including kids.

import base64
import io
import json
import time
import requests
import streamlit as st
from PIL import Image

# Groq's model names (checked in December 2026). If Groq changes them, update these lists.
# If the first model is busy, I try the next one.
TEXT_MODELS = ["openai/gpt-oss-120b", "openai/gpt-oss-20b"]   # fast and careful with words
PICTURE_MODELS = ["qwen/qwen3.8-27b"]                         # this one can read screenshots
VOICE_MODEL = "whisper-large-v3"                              # this one writes down speech

CHAT_ADDRESS = "https://api.groq.com/openai/v1/chat/completions"
VOICE_ADDRESS = "https://api.groq.com/openai/v1/audio/transcriptions"

# The AI sometimes forgets some of my rules, so I remind it at the end.
REMINDER = """

IMPORTANT REMINDERS:
- Answer in the language the student used. If the message is in English, or is just one
  slang word or emoji, answer in English. Only answer in Hindi if the message is in Hindi.
- Write politely and clearly, in complete sentences, like a caring teacher or counsellor.
  Do not use slang or casual words such as "bro", "lol", "gonna" or "yaar" in your own words.
- "kinder_version" is NOT advice. It is the actual message the student could send instead,
  written as the student ("I", "we"), polite and kind. Example: "Let's practise together so
  we can all get faster." Never start it with "You could" or "Try to".
- In "reason" and "feelings", don't TRANSLATE insults into English (for example, don't turn
  "pagal" into an English insult). Write "they used a Hindi word that means you are silly".
- For a SCREENSHOT, don't copy the mean words or slang from the picture. Describe them
  softly, for example "they told Sam to go outside and said he plays badly".
"""


def ask_ai(api_key, question, prompt, temperature=0.3, picture=None):
    # Asks the AI a question and gives back the answer as a dictionary.
    # If anything goes wrong, it gives back None (and the app uses its offline backup).
    # temperature: 0 = always the same answer, 1 = more creative.
    # picture: a screenshot the student uploaded (or None).

    # A speed log: every step and how long it took (shown in the sidebar)
    st.session_state["ai_log"] = []
    start = time.time()

    if picture is None:
        content = question
        models = TEXT_MODELS
    else:
        address = picture_to_text(picture)
        content = [{"type": "image_url", "image_url": {"url": address}},
                   {"type": "text", "text": question}]
        models = PICTURE_MODELS

    errors = []   # one line for each model that failed
    for model in models:
        step_start = time.time()
        try:
            answer = ask_one_model(api_key, model, content, prompt, temperature)
            log(model + ": OK " + seconds(step_start))
            st.session_state["model"] = model + " (Groq)"   # remember which model worked
            st.session_state["ai_time"] = round(time.time() - start, 1)
            if type(answer) != dict:
                return None     # the answer was in the wrong shape
            return answer
        except Exception as error:
            message = str(error)
            log(model + ": failed (" + message[:30] + ") " + seconds(step_start))
            errors.append(model + ": " + message[:150])
            if "401" in message:
                break           # the key is wrong, no point trying other models

    show_error(errors)
    return None


def picture_to_text(picture):
    # Makes the screenshot smaller (big phone screenshots use up my free limit very fast),
    # then turns it into text (base64) so it can be sent over the internet.
    small = Image.open(picture).convert("RGB")
    small.thumbnail((1000, 1280))   # the biggest width and height. It keeps its shape.
    file = io.BytesIO()
    small.save(file, format="JPEG", quality=85)
    return "data:image/jpeg;base64," + base64.b64encode(file.getvalue()).decode()


def ask_one_model(api_key, model, content, prompt, temperature):
    # Asks ONE model one question. Gives back the answer as a dictionary.
    body = {
        "model": model,
        "messages": [
            {"role": "system", "content": prompt + REMINDER},   # my instructions for the AI
            {"role": "user", "content": content},               # the message or screenshot
        ],
        "response_format": {"type": "json_object"},   # answer in JSON (like a Python dictionary)
        "temperature": temperature,
    }
    # "Thinking" makes the AI slow. My app doesn't need much of it, so I turn it down.
    if "gpt-oss" in model:
        body["reasoning_effort"] = "low"
    else:
        body["reasoning_effort"] = "none"

    # timeout = 7 seconds for each model, so the student never waits more than about 15 seconds
    response = requests.post(CHAT_ADDRESS, headers={"Authorization": "Bearer " + api_key},
                             json=body, timeout=7)
    if response.status_code != 200:
        raise Exception(str(response.status_code) + " " + response.text[:150])
    return json.loads(response.json()["choices"][0]["message"]["content"])


def write_down_voice(api_key, recording):
    # Turns a voice recording into words. Gives back the words ("" if it didn't work).
    st.session_state["ai_log"] = []
    start = time.time()
    try:
        response = requests.post(VOICE_ADDRESS, headers={"Authorization": "Bearer " + api_key},
                                 files={"file": ("voice.wav", recording.getvalue(), recording.type)},
                                 data={"model": VOICE_MODEL, "temperature": "0"}, timeout=15)
        if response.status_code != 200:
            raise Exception(str(response.status_code) + " " + response.text[:150])
        log(VOICE_MODEL + ": OK " + seconds(start))
        return response.json()["text"].strip()
    except Exception as error:
        log(VOICE_MODEL + ": failed (" + str(error)[:30] + ") " + seconds(start))
        return ""


def log(text):
    # Adds one line to the speed log.
    if "ai_log" not in st.session_state:
        st.session_state["ai_log"] = []
    st.session_state["ai_log"].append(text)


def seconds(start):
    # How many seconds since "start", as text like "1.2s".
    return str(round(time.time() - start, 1)) + "s"


def show_error(errors):
    # Shows a simple message about what went wrong. "errors" has one line per model.
    error = "\n".join(errors)

    if "401" in error:
        hint = "The API key is not valid. A new key can be created at console.groq.com."
    elif "timeout" in error.lower() or "timed out" in error.lower():
        hint = "The internet connection is too slow at the moment."
    elif "429" in error:
        hint = "The free usage limit has been reached. Please wait a minute and try again."
    elif "503" in error:
        hint = "The AI is very busy at the moment. Please try again in a few seconds."
    else:
        hint = "Something went wrong while contacting the AI."

    st.warning("The AI is not available. " + hint + " Second Thought is using its offline check instead.")
    with st.expander("Error details (for the developer)"):
        st.code(error[:1500])
