# stranger_quiz.py - 🎯 Safe or Stranger? (a quiz in the Play tab)
# 5 messages from someone online. For each one, you tap "✅ Safe" or "🚩 Stranger".
# It teaches the same warning signs my Stranger alert looks for:
#   secrecy ("don't tell your parents"), flattery and gifts, and asking for personal things.
# No AI and no internet needed. The 5 messages are picked at random from 10, so it's new each time.

import html
import random
import streamlit as st
from words import w

HOW_MANY = 5   # questions in one round

# [message, the right answer, why]
QUESTIONS = [
    ["you're so mature for your age 😊 don't tell your parents we talk ok?", "stranger",
     "Asking you to keep a secret from your parents is the biggest warning sign. A safe person never does that."],
    ["Hey, it's Riya from class! Did you finish the science homework?", "safe",
     "A classmate you know, asking about homework. Nothing personal, no secrets."],
    ["I'll send you free game coins 🎁 just tell me which school you go to", "stranger",
     "A gift in exchange for personal information (your school) is a trick strangers use."],
    ["GG! That was a great match, want to play again tomorrow?", "safe",
     "A friendly message about the game, and it doesn't ask for anything personal."],
    ["you're really pretty, send me a photo of you? I won't show anyone", "stranger",
     "Flattery, then asking for a photo, then promising to keep it secret: three warning signs."],
    ["Mum says dinner is at 8, come down when you're done 🍲", "safe",
     "A family message. Nothing strange about it."],
    ["let's talk on a different app, this one is boring. what's your number?", "stranger",
     "Moving to a private app and asking for your phone number is how strangers get you alone."],
    ["Reminder: the school trip forms are due on Friday", "safe",
     "A normal school reminder. It doesn't ask for anything."],
    ["nobody understands you like I do. we should meet, just us 🤫", "stranger",
     "Saying only they understand you, plus meeting alone in secret: stop replying and tell an adult."],
    ["Congrats on the art prize! Your drawing was amazing 🎨", "safe",
     "Praise for something real, from someone who knows you, and they don't ask for anything back."],
]


def stranger_restart():
    # A new round: 5 questions picked at random from the 10
    st.session_state["sq_questions"] = random.sample(QUESTIONS, HOW_MANY)
    st.session_state["sq_number"] = 0
    st.session_state["sq_score"] = 0
    st.session_state["sq_last"] = None


def stranger_answer(choice):
    # Runs when Safe or Stranger is tapped
    question = st.session_state["sq_questions"][st.session_state["sq_number"]]
    st.session_state["sq_last"] = (choice == question[1])
    if choice == question[1]:
        st.session_state["sq_score"] = st.session_state["sq_score"] + 1


def stranger_next():
    st.session_state["sq_number"] = st.session_state["sq_number"] + 1
    st.session_state["sq_last"] = None
    if st.session_state["sq_number"] == HOW_MANY:
        st.session_state["sq_party"] = True   # balloons are allowed ONE time


def stranger_quiz():
    st.subheader(w("sq_title"))
    st.caption(w("sq_intro"))
    if "sq_questions" not in st.session_state:
        stranger_restart()

    number = st.session_state["sq_number"]
    score = st.session_state["sq_score"]

    # The end of the round
    if number >= HOW_MANY:
        if score == HOW_MANY:
            if st.session_state.get("sq_party") == True:
                st.balloons()
                st.session_state["sq_party"] = False
            st.success("🛡️ " + str(score) + "/" + str(HOW_MANY) + " — " + w("sq_perfect"))
        else:
            st.info("⭐ " + str(score) + "/" + str(HOW_MANY) + " — " + w("sq_end"))
        st.caption(w("sq_remember"))
        st.button(w("sq_again"), on_click=stranger_restart, use_container_width=True)
        return

    question = st.session_state["sq_questions"][number]
    st.progress(number / HOW_MANY, text=str(number + 1) + " / " + str(HOW_MANY) + "  ·  ⭐ " + str(score))
    st.markdown('<div class="chat bubble-theirs quiz-card"><div class="chat-text">'
                + html.escape(question[0]) + '</div></div>', unsafe_allow_html=True)

    last = st.session_state["sq_last"]
    if last is None:
        left, right = st.columns(2)
        left.button(w("sq_safe"), on_click=stranger_answer, args=["safe"], use_container_width=True)
        right.button(w("sq_stranger"), on_click=stranger_answer, args=["stranger"], use_container_width=True)
    else:
        if last == True:
            st.success("✅ " + w("quiz_right") + " " + question[2])
        else:
            st.error("❌ " + w("quiz_wrong") + " " + question[2])
        st.button(w("quiz_next"), on_click=stranger_next, type="primary", use_container_width=True)
