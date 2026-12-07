# ai_helper.py
# This file talks to Google's Gemini AI.
# Both parts of my app use it: the message checker and the Life Online game.

import json
import streamlit as st
from google import genai
from google.genai import types


def find_models(client):
    # Google sometimes changes model names, so I ask Google which models I can use.
    # I only ask once, then remember the list in st.session_state.
    if "models" in st.session_state:
        return st.session_state["models"]

    good_models = []
    for model in client.models.list():
        name = model.name.replace("models/", "")

        # I want fast "flash" models that can write text
        if "flash" not in name:
            continue
        if "image" in name or "tts" in name or "audio" in name or "live" in name:
            continue
        if "preview" in name or "exp" in name:
            continue
        good_models.append(name)

    # Sort so the newest model is first (gemini-3 comes before gemini-2)
    good_models.sort(reverse=True)

    # "Lite" models answer in about 1 second. The big ones can take 10-25 seconds
    # or be too busy. So I put the lite models at the front of the list.
    lite_models = []
    other_models = []
    for name in good_models:
        if "lite" in name:
            lite_models.append(name)
        else:
            other_models.append(name)
    good_models = lite_models + other_models

    if len(good_models) == 0:
        good_models = ["gemini-3.5-flash-lite"]

    st.session_state["models"] = good_models
    return good_models


def make_settings(prompt, temperature, model, fast):
    # The settings I send with every question.
    if fast == False:
        return types.GenerateContentConfig(
            system_instruction=prompt,             # my instructions for the AI
            response_mime_type="application/json", # answer in JSON (like a Python dictionary)
            temperature=temperature,               # 0 = always the same, 1 = more creative
        )

    # "Thinking" makes the AI slow. My app doesn't need it, so I turn it down.
    if "gemini-2" in model:
        thinking = types.ThinkingConfig(thinking_budget=0)
    else:
        thinking = types.ThinkingConfig(thinking_level="low")

    return types.GenerateContentConfig(
        system_instruction=prompt,
        response_mime_type="application/json",
        temperature=temperature,
        thinking_config=thinking,
    )


def ask_gemini(api_key, question, prompt, temperature=0.3):
    # Sends a question to Gemini and gives back the answer as a dictionary.
    # If anything goes wrong, it gives back None (and the app uses its backup).
    try:
        # timeout = 15000 milliseconds (15 seconds). If the internet is slow,
        # the app stops waiting and uses the offline backup, so it never freezes.
        # attempts = 1: if a model is busy, don't wait and ask it again (Google's
        # library would retry 5 times, which wastes ~20 seconds). My loop below
        # just tries the next model instead.
        settings = types.HttpOptions(timeout=15000, retry_options=types.HttpRetryOptions(attempts=1))
        client = genai.Client(api_key=api_key, http_options=settings)
        models = find_models(client)
    except Exception as error:
        show_error(str(error))
        return None

    last_error = ""

    # Try each model. If one is busy or out of free uses, try the next one.
    for model in models:
        try:
            try:
                settings = make_settings(prompt, temperature, model, fast=True)
                response = client.models.generate_content(model=model, contents=question, config=settings)
            except Exception as error:
                if "thinking" not in str(error).lower():
                    raise error
                # This model can't turn thinking down, so ask again normally
                settings = make_settings(prompt, temperature, model, fast=False)
                response = client.models.generate_content(model=model, contents=question, config=settings)

            answer = json.loads(response.text)
            st.session_state["model"] = model   # remember which model worked
            if type(answer) != dict:
                return None                     # the answer was in the wrong shape
            return answer

        except Exception as error:
            last_error = str(error)
            if "API key" in last_error or "API_KEY" in last_error:
                break   # the key is wrong, no point trying other models
            if "timeout" in last_error.lower() or "timed out" in last_error.lower():
                last_error = "timeout: " + last_error
                break   # the internet is too slow, don't keep waiting

    show_error(last_error)
    return None


def show_error(error):
    # Shows a simple message about what went wrong.
    if "API key" in error or "API_KEY" in error:
        hint = "Your API key is not valid. Make a new one in AI Studio."
    elif "429" in error or "RESOURCE_EXHAUSTED" in error:
        hint = "Free limit reached. Wait a minute and try again. (The free plan also has a daily limit, so keep a backup key.)"
    elif "timeout" in error.lower() or "timed out" in error.lower():
        hint = "The internet is too slow right now."
    else:
        hint = "Something went wrong talking to the AI."

    st.warning("AI is not available: " + hint + " Using the offline backup instead.")
    with st.expander("Error details (for fixing)"):
        st.code(error[:600])
