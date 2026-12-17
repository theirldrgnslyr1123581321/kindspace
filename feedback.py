# feedback.py - 📝 the feedback form (in its own 📝 Feedback tab)
# People type their name, their email (only if they want to), answer 4 quick questions,
# and write their feedback in a box.
#
# Where do the answers go?
# Streamlit Cloud forgets saved files every time the app restarts, so the answers are sent
# to my Google Form instead. Google keeps every answer safe, and I can see them all there.
#
# To connect my Google Form: make a form with the same 7 questions (in the same order),
# then copy its "pre-filled link". The form's ID and the entry numbers come from that link.
# If FORM_ID is empty, the form still shows, but the answers can't be saved yet.

import requests
import streamlit as st
from words import w

FORM_ID = "1FAIpQLScHt6IDrIa35QOOKdxRr9MgEQ3Ky9ZXv7_UqZE6qqxcMREeEw"   # the long code in my form's link

# The entry number of each question in my Google Form
ENTRY = {
    "name": "701981021",
    "email": "192696043",
    "rating": "1407548706",
    "liked": "345636698",
    "tell": "1099747367",
    "think": "385199140",
    "feedback": "1600756666",
}

# The answers are sent in English, spelled EXACTLY like the choices in my Google Form
# (Google says no to an answer that is spelled differently).
# The app shows them in the language picked in ⚙️ (the words are in words.py).
# "__other_option__" is Google's name for the "Other" choice.
LIKED = ["Message Checker", "Stranger Alert", "Life Online Game", "Slang Decoder",
         "The Calm Corner (Community)", "Talk it out", "__other_option__"]
THINK = ["Yes", "A Little", "No"]
TELL = ["Yes", "Maybe", "No"]


def send_to_google_form(answers):
    # Sends the answers to my Google Form. Gives back True if it worked.
    if FORM_ID == "":
        return False
    data = {}
    for name in answers:
        if ENTRY[name] != "":
            data["entry." + ENTRY[name]] = answers[name]
    # The "Other" choice also needs words to go with it
    if answers.get("liked") == "__other_option__":
        data["entry." + ENTRY["liked"] + ".other_option_response"] = "Something else"
    try:
        url = "https://docs.google.com/forms/d/e/" + FORM_ID + "/formResponse"
        reply = requests.post(url, data=data, timeout=10)
        return reply.status_code == 200
    except Exception:
        return False


def feedback_form():
    st.subheader(w("fb_title"))
    st.caption(w("fb_intro"))

    # A form: nothing is sent until the Send button is pressed
    with st.form("feedback_form", clear_on_submit=True):
        name = st.text_input(w("fb_name"), max_chars=60)
        email = st.text_input(w("fb_email"), max_chars=100, placeholder="name@example.com")
        st.caption(w("fb_email_note"))

        st.write(w("fb_rating"))
        stars = st.feedback("stars", key="fb_stars")   # 0 to 4, so I add 1 to get 1 to 5 stars

        liked = st.radio(w("fb_liked"), range(len(LIKED)), index=None,
                         format_func=lambda number: w("fb_liked_" + str(number)))
        think = st.radio(w("fb_think"), range(len(THINK)), index=None, horizontal=True,
                         format_func=lambda number: w("fb_think_" + str(number)))
        tell = st.radio(w("fb_tell"), range(len(TELL)), index=None, horizontal=True,
                        format_func=lambda number: w("fb_tell_" + str(number)))

        feedback = st.text_area(w("fb_box"), max_chars=1000, height=120, placeholder=w("fb_box_hint"))
        sent = st.form_submit_button(w("fb_send"), type="primary", use_container_width=True)

    if sent:
        # My Google Form needs a name, the stars, "liked the most" and "think before sending".
        # I also want the feedback box filled in. Email and "recommend" can be left empty.
        if name.strip() == "" or feedback.strip() == "" or stars is None or liked is None or think is None:
            st.warning(w("fb_need"))
            return
        if email.strip() != "" and ("@" not in email or "." not in email):
            st.warning(w("fb_bad_email"))
            return

        answers = {"name": name.strip(), "email": email.strip(), "feedback": feedback.strip()}
        if stars is not None:
            answers["rating"] = str(stars + 1)
        if liked is not None:
            answers["liked"] = LIKED[liked]
        if think is not None:
            answers["think"] = THINK[think]
        if tell is not None:
            answers["tell"] = TELL[tell]

        if send_to_google_form(answers):
            st.success(w("fb_thanks"))
        else:
            st.info(w("fb_not_saved"))
