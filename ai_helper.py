# ai_helper.py
# This file talks to the AI: Google's Gemini first, and Groq as a backup.
# All parts of my app use it: the message checker, the Life Online game and the Slang Decoder.

import base64
import json
import time
import requests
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
    # Asks the AI a question and gives back the answer as a dictionary.
    # If anything goes wrong, it gives back None (and the app uses its offline backup).
    #
    # The order I try things in:
    #   1. Gemini's fastest model
    #   2. Groq (a different AI company), if I have a Groq key
    #   3. Gemini's other models
    # So if Google's servers are busy, Groq answers instead of making the student wait.

    # A speed log: every step and how long it took (shown in the sidebar)
    st.session_state["ai_log"] = []
    start = time.time()
    groq_key = st.session_state.get("groq_key", "")

    if groq_key == "":
        answer, errors = try_gemini(api_key, question, prompt, temperature, "all")
    else:
        answer, errors = try_gemini(api_key, question, prompt, temperature, "first")
        if answer is None and len(errors) > 0:
            log("Gemini is busy, asking Groq")
            answer, more_errors = ask_groq(groq_key, question, prompt, temperature)
            errors = errors + more_errors
            # If my Groq key reached its free limit (error 429), try my Groq backup key
            groq_backup = st.session_state.get("groq_backup_key", "")
            if answer is None and groq_backup != "" and "429" in "\n".join(more_errors):
                log("Groq key is tired, trying the Groq backup key")
                answer, more_errors = ask_groq(groq_backup, question, prompt, temperature)
                errors = errors + more_errors
                if answer is not None:
                    st.session_state["model"] = st.session_state["model"] + " (backup key)"
        if answer is None and len(errors) > 0:
            log("Groq didn't work, trying Gemini's other models")
            answer, more_errors = try_gemini(api_key, question, prompt, temperature, "rest")
            errors = errors + more_errors

    if answer is not None:
        st.session_state["ai_time"] = round(time.time() - start, 1)
        return answer
    if len(errors) > 0:
        show_error(errors)
    return None


def try_gemini(api_key, question, prompt, temperature, which):
    # Tries Gemini with my main key, and my backup key if the main one runs out.
    # "which" says which models to try: "first", "rest" or "all".
    # Gives back two things: the answer (or None) and a list of errors.

    # I can have a second (backup) key. It is only used when a key reaches its free limit.
    backup_key = st.session_state.get("backup_key", "")
    keys = [api_key]
    if backup_key != "" and backup_key != api_key:
        if st.session_state.get("main_key_tired") == True:
            keys = [backup_key, api_key]   # main key ran out earlier, so start with the backup
        else:
            keys = [api_key, backup_key]

    all_errors = []
    for key in keys:
        if key == backup_key:
            log("Trying the backup key")
        answer, errors = try_one_key(key, question, prompt, temperature, which)
        all_errors = all_errors + errors

        if answer is not None:
            if key == backup_key:
                st.session_state["model"] = st.session_state["model"] + " (backup key)"
            return answer, []
        if len(errors) == 0:
            return None, []   # the AI answered, but in the wrong shape

        text = "\n".join(errors)
        if "429" not in text and "RESOURCE_EXHAUSTED" not in text:
            break             # not a "free limit" problem, so another key won't help
        if key == api_key:
            st.session_state["main_key_tired"] = True

    return None, all_errors


# ---------- Groq: my backup AI from a different company ----------
# Groq's model names (checked in December 2026). If Groq changes them, update this list.
GROQ_TEXT_MODELS = ["openai/gpt-oss-120b", "openai/gpt-oss-20b"]   # fast and careful with words
GROQ_PICTURE_MODELS = ["qwen/qwen3.8-27b"]                        # this one can read screenshots

# Groq's models sometimes forget two of my rules, so I remind them at the end.
GROQ_REMINDER = """

IMPORTANT REMINDERS:
- Answer in the language the student used. If the message is in English, or is just one
  slang word or emoji, answer in English. Only answer in Hindi if the message is in Hindi.
- In "reason" and "feelings", don't TRANSLATE insults into English (for example, don't turn
  "pagal" into an English insult). Write "they used a Hindi word that means you are silly".
- For a SCREENSHOT, don't copy the mean words or slang from the picture. Describe them
  softly, for example "they told Sam to go outside and said he plays badly".
"""


def ask_groq(groq_key, question, prompt, temperature):
    # Asks Groq the same question. Gives back the answer (or None) and a list of errors.

    # The question is either text, or [picture, text] for a screenshot.
    if type(question) == list:
        content = []
        for part in question:
            if type(part) == str:
                content.append({"type": "text", "text": part})
            elif part.inline_data.mime_type.startswith("audio"):
                # My Groq models can't listen to voice recordings, so only Gemini does that
                return None, ["Groq: can't listen to voice recordings"]
            else:
                # Turn the picture into text (base64) so it can be sent to Groq
                picture = base64.b64encode(part.inline_data.data).decode()
                url = "data:" + part.inline_data.mime_type + ";base64," + picture
                content.append({"type": "image_url", "image_url": {"url": url}})
        models = GROQ_PICTURE_MODELS
    else:
        content = question
        models = GROQ_TEXT_MODELS

    errors = []
    for model in models:
        step_start = time.time()
        body = {
            "model": model,
            "messages": [
                {"role": "system", "content": prompt + GROQ_REMINDER},   # my instructions
                {"role": "user", "content": content},    # the message or screenshot
            ],
            "response_format": {"type": "json_object"},  # answer in JSON
            "temperature": temperature,
        }
        # Turn "thinking" down so it answers fast
        if "gpt-oss" in model:
            body["reasoning_effort"] = "low"
        else:
            body["reasoning_effort"] = "none"

        try:
            response = requests.post("https://api.groq.com/openai/v1/chat/completions",
                                     headers={"Authorization": "Bearer " + groq_key},
                                     json=body, timeout=10)
            if response.status_code != 200:
                raise Exception(str(response.status_code) + " " + response.text[:150])
            text = response.json()["choices"][0]["message"]["content"]
            answer = json.loads(text)
            log("Groq " + model + ": OK " + seconds(step_start))
            st.session_state["model"] = model + " (Groq)"
            if type(answer) != dict:
                return None, []
            return answer, []
        except Exception as error:
            message = str(error)
            log("Groq " + model + ": failed (" + message[:30] + ") " + seconds(step_start))
            errors.append("Groq " + model + ": " + message[:150])

    return None, errors


def try_one_key(api_key, question, prompt, temperature, which="all"):
    # Tries the Gemini models with one key.
    # Gives back two things: the answer (or None) and a list of errors.
    try:
        # timeout = 10000 milliseconds (10 seconds) for EACH model. A lite model normally
        # answers in 1-3 seconds, but sometimes one gets stuck. After 10 seconds I stop
        # waiting and try the next model. (Google doesn't allow less than 10 seconds.)
        # attempts = 1: Google's library would quietly retry 5 times, which wastes
        # ~20 seconds. My own loop below decides when to try again.
        step_start = time.time()
        settings = types.HttpOptions(timeout=10000, retry_options=types.HttpRetryOptions(attempts=1))
        client = genai.Client(api_key=api_key, http_options=settings)
        models = find_models(client)
        if which == "first":
            models = models[:1]    # only the fastest model
        elif which == "rest":
            models = models[1:]    # all the others
        log("Getting ready: " + seconds(step_start))
    except Exception as error:
        return None, [str(error)]

    all_errors = []      # one line for each model that failed
    key_start = time.time()

    for model in models:
        # Never keep the student waiting more than about 15 seconds in total.
        # After that the offline backup answers instead.
        if time.time() - key_start > 15:
            log("Taking too long, stopping")
            break

        # Ask this model. If it says "busy" (error 503), wait 1 second and ask
        # it ONE more time, because busy moments usually pass very quickly.
        for attempt in [1, 2]:
            step_start = time.time()
            try:
                answer = ask_one_model(client, model, question, prompt, temperature)
                log(model + ": OK " + seconds(step_start))
                st.session_state["model"] = model   # remember which model worked
                if type(answer) != dict:
                    return None, []                 # the answer was in the wrong shape
                return answer, []
            except Exception as error:
                message = str(error)
                log(model + ": failed (" + message[:30] + ") " + seconds(step_start))
                if "503" in message and attempt == 1:
                    log(model + ": busy, asking again in 1 second")
                    time.sleep(1)
                    continue
                all_errors.append(model + ": " + message[:150])
                break

        if "API key" in message or "API_KEY" in message:
            break   # the key is wrong, no point trying other models

    return None, all_errors


def ask_one_model(client, model, question, prompt, temperature):
    # Asks ONE model one question. Gives back the answer as a dictionary.
    try:
        settings = make_settings(prompt, temperature, model, fast=True)
        response = client.models.generate_content(model=model, contents=question, config=settings)
    except Exception as error:
        if "thinking" not in str(error).lower():
            raise error
        # This model can't turn thinking down, so ask again normally
        settings = make_settings(prompt, temperature, model, fast=False)
        response = client.models.generate_content(model=model, contents=question, config=settings)
    return json.loads(response.text)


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
