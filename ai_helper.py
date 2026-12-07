# ai_helper.py
# This file talks to Google's Gemini AI.
# Both parts of my app use it: the message checker and the Life Online game.

import json
import time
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
        # Google switched off the gemini-2 models for new users (error 404)
        if name.startswith("gemini-2") or name.startswith("gemini-1"):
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

    # I can have a second (backup) key. It is only used when a key reaches its free limit.
    backup_key = st.session_state.get("backup_key", "")
    keys = [api_key]
    if backup_key != "" and backup_key != api_key:
        if st.session_state.get("main_key_tired") == True:
            keys = [backup_key, api_key]   # main key ran out earlier, so start with the backup
        else:
            keys = [api_key, backup_key]

    # A speed log: every step and how long it took (shown in the sidebar)
    st.session_state["ai_log"] = []
    start = time.time()

    all_errors = []
    for key in keys:
        if key == backup_key:
            log("Trying the backup key")
        answer, errors = try_one_key(key, question, prompt, temperature)
        all_errors = all_errors + errors

        if answer is not None:
            if key == backup_key:
                st.session_state["model"] = st.session_state["model"] + " (backup key)"
            st.session_state["ai_time"] = round(time.time() - start, 1)
            return answer
        if len(errors) == 0:
            return None   # the AI answered, but in the wrong shape

        text = "\n".join(errors)
        if "429" not in text and "RESOURCE_EXHAUSTED" not in text:
            break         # not a "free limit" problem, so another key won't help
        if key == api_key:
            st.session_state["main_key_tired"] = True

    show_error(all_errors)
    return None


def try_one_key(api_key, question, prompt, temperature):
    # Tries all the models with one key.
    # Gives back two things: the answer (or None) and a list of errors.
    try:
        # timeout = 15000 milliseconds (15 seconds). If the internet is slow,
        # the app stops waiting and uses the offline backup, so it never freezes.
        # attempts = 1: if a model is busy, don't wait and ask it again (Google's
        # library would retry 5 times, which wastes ~20 seconds). My loop below
        # just tries the next model instead.
        step_start = time.time()
        settings = types.HttpOptions(timeout=15000, retry_options=types.HttpRetryOptions(attempts=1))
        client = genai.Client(api_key=api_key, http_options=settings)
        models = find_models(client)
        log("Getting ready: " + seconds(step_start))
    except Exception as error:
        return None, [str(error)]

    all_errors = []      # one line for each model that failed
    stop_trying = False

    # Try each model. If one is busy or out of free uses, try the next one.
    # If ALL of them fail because they are BUSY, wait 2 seconds and try once more
    # (busy moments pass quickly).
    for round_number in [1, 2]:
        if round_number == 2:
            if "503" not in "\n".join(all_errors):
                break   # nothing was just busy, so trying again won't help
            log("Everything busy, waiting 2 seconds")
            time.sleep(2)

        for model in models:
            step_start = time.time()
            try:
                try:
                    settings = make_settings(prompt, temperature, model, fast=True)
                    response = client.models.generate_content(model=model, contents=question, config=settings)
                except Exception as error:
                    if "thinking" not in str(error).lower():
                        raise error
                    # This model can't turn thinking down, so ask again normally
                    log(model + ": can't turn thinking down, asking again")
                    settings = make_settings(prompt, temperature, model, fast=False)
                    response = client.models.generate_content(model=model, contents=question, config=settings)

                answer = json.loads(response.text)
                log(model + ": OK " + seconds(step_start))
                st.session_state["model"] = model   # remember which model worked
                if type(answer) != dict:
                    return None, []                 # the answer was in the wrong shape
                return answer, []

            except Exception as error:
                message = str(error)
                all_errors.append(model + ": " + message[:150])
                log(model + ": failed (" + message[:30] + ") " + seconds(step_start))
                if "API key" in message or "API_KEY" in message:
                    stop_trying = True   # the key is wrong, no point trying other models
                    break
                if "timeout" in message.lower() or "timed out" in message.lower():
                    stop_trying = True   # the internet is too slow, don't keep waiting
                    break

        if stop_trying:
            break

    return None, all_errors


def log(text):
    # Adds one line to the speed log.
    if "ai_log" not in st.session_state:
        st.session_state["ai_log"] = []
    st.session_state["ai_log"].append(text)


def seconds(start):
    # How many seconds since "start", as text like "1.2s".
    return str(round(time.time() - start, 1)) + "s"


def show_error(errors):
    # Shows a simple message about what went wrong.
    # "errors" can be one error, or a list with one line per model.
    if type(errors) == str:
        errors = [errors]
    error = "\n".join(errors)

    # I look at ALL the errors, not just the last one, to find the real reason.
    if "API key" in error or "API_KEY" in error:
        hint = "Your API key is not valid. Make a new one in AI Studio."
    elif "timeout" in error.lower() or "timed out" in error.lower():
        hint = "The internet is too slow right now."
    elif "429" in error or "RESOURCE_EXHAUSTED" in error:
        hint = "Free limit reached. Wait a minute and try again. (The free plan also has a daily limit, so keep a backup key.)"
    elif "503" in error or "UNAVAILABLE" in error:
        hint = "Google's AI is very busy right now. Try again in a few seconds."
    else:
        hint = "Something went wrong talking to the AI."

    st.warning("AI is not available: " + hint + " Using the offline backup instead.")
    with st.expander("Error details (for fixing)"):
        st.code(error[:1500])
