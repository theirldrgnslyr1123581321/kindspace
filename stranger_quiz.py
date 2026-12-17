# stranger_quiz.py - 2 quick quizzes in the Play tab:
#   🎯 Safe or Stranger?  - is this message safe, or a stranger trying to trick you?
#   🕵️ Scam or Real?      - is this message real, or a scam? (great for parents and grandparents too)
# Both work the same way, so they share the same code below. Only the questions and words are different.
# No AI and no internet needed. Each round picks 5 questions at random from 10, so it's new each time.

import html
import random
import streamlit as st
from words import w

HOW_MANY = 5   # questions in one round

# [message, the right answer, why]
# The right answer is "good" (safe / real) or "bad" (stranger / scam)
STRANGER_QUESTIONS = [
    ["you're so mature for your age 😊 don't tell your parents we talk ok?", "bad",
     "Asking you to keep a secret from your parents is the biggest warning sign. A safe person never does that."],
    ["Hey, it's Riya from class! Did you finish the science homework?", "good",
     "A classmate you know, asking about homework. Nothing personal, no secrets."],
    ["I'll send you free game coins 🎁 just tell me which school you go to", "bad",
     "A gift in exchange for personal information (your school) is a trick strangers use."],
    ["GG! That was a great match, want to play again tomorrow?", "good",
     "A friendly message about the game, and it doesn't ask for anything personal."],
    ["you're really pretty, send me a photo of you? I won't show anyone", "bad",
     "Flattery, then asking for a photo, then promising to keep it secret: three warning signs."],
    ["Mum says dinner is at 8, come down when you're done 🍲", "good",
     "A family message. Nothing strange about it."],
    ["let's talk on a different app, this one is boring. what's your number?", "bad",
     "Moving to a private app and asking for your phone number is how strangers get you alone."],
    ["Reminder: the school trip forms are due on Friday", "good",
     "A normal school reminder. It doesn't ask for anything."],
    ["nobody understands you like I do. we should meet, just us 🤫", "bad",
     "Saying only they understand you, plus meeting alone in secret: stop replying and tell an adult."],
    ["Congrats on the art prize! Your drawing was amazing 🎨", "good",
     "Praise for something real, from someone who knows you, and they don't ask for anything back."],
]

SCAM_QUESTIONS = [
    ["Dear customer, your bank KYC has expired. Update now or your account will be blocked: bit.ly/kyc-upd8", "bad",
     "Banks never send KYC links by SMS. The rush (\"blocked today\") and the short link are scam signs."],
    ["Your OTP for login is 482913. Do not share it with anyone, including bank staff.", "good",
     "This is a real OTP message: it only TELLS you the code and warns you not to share it."],
    ["Congratulations! You won Rs 25,00,000 in the lucky draw 🎉 Pay Rs 999 processing fee to claim.", "bad",
     "You can't win a draw you never entered. Asking you to pay first is always a scam."],
    ["Hi Papa, this is my new number, my phone broke. Urgently need Rs 5,000, please send on GPay, will explain later", "bad",
     "A \"new number\" asking for money urgently is a common trick. Call your child's OLD number first to check."],
    ["Your electricity bill of Rs 1,240 is due on 25th. Pay through the official app or website.", "good",
     "A normal reminder. It doesn't ask for an OTP or send a strange link, and it tells you to use the official app."],
    ["This is the police. Your son is arrested. Pay Rs 50,000 now on this number or he goes to jail. Don't tell anyone.", "bad",
     "Police never ask for money on the phone. \"Don't tell anyone\" is a scam sign. Call your son and dial 1930."],
    ["Part-time job! Earn Rs 3,000 a day just by liking YouTube videos. Join our Telegram group.", "bad",
     "Easy money for likes is a famous scam. First they pay a little, then they ask you to \"invest\" and take it all."],
    ["Your Amazon order #405-1182 has been delivered. Rate your delivery in the app.", "good",
     "A normal delivery message. It doesn't ask for money, an OTP or personal details."],
    ["Sir, I sent Rs 2,000 to your UPI by mistake 🙏 please send it back, it's my mother's medicine money", "bad",
     "Check your bank app yourself. Often no money came, or it's a trick request. Don't send anything."],
    ["Reminder from your school: Parent-teacher meeting on Saturday at 10 am in Room 12.", "good",
     "A normal school message with no link and nothing to pay."],
]

# Each quiz: its questions, and how its word names start in words.py ("sq_title", "scam_title", ...)
QUIZZES = {
    "stranger": {"questions": STRANGER_QUESTIONS, "words": "sq"},
    "scam": {"questions": SCAM_QUESTIONS, "words": "scam"},
}


def quiz_restart(name):
    # A new round: 5 questions picked at random from the 10
    st.session_state[name + "_questions"] = random.sample(QUIZZES[name]["questions"], HOW_MANY)
    st.session_state[name + "_number"] = 0
    st.session_state[name + "_score"] = 0
    st.session_state[name + "_last"] = None


def quiz_answer(name, choice):
    # Runs when a button is tapped
    question = st.session_state[name + "_questions"][st.session_state[name + "_number"]]
    st.session_state[name + "_last"] = (choice == question[1])
    if choice == question[1]:
        st.session_state[name + "_score"] = st.session_state[name + "_score"] + 1


def quiz_next(name):
    st.session_state[name + "_number"] = st.session_state[name + "_number"] + 1
    st.session_state[name + "_last"] = None
    if st.session_state[name + "_number"] == HOW_MANY:
        st.session_state[name + "_party"] = True   # balloons are allowed ONE time


def quick_quiz(name):
    # name is "stranger" or "scam"
    start = QUIZZES[name]["words"]
    st.subheader(w(start + "_title"))
    st.caption(w(start + "_intro"))
    if name + "_questions" not in st.session_state:
        quiz_restart(name)

    number = st.session_state[name + "_number"]
    score = st.session_state[name + "_score"]

    # The end of the round
    if number >= HOW_MANY:
        if score == HOW_MANY:
            if st.session_state.get(name + "_party") == True:
                st.balloons()
                st.session_state[name + "_party"] = False
            st.success("🛡️ " + str(score) + "/" + str(HOW_MANY) + " — " + w(start + "_perfect"))
        else:
            st.info("⭐ " + str(score) + "/" + str(HOW_MANY) + " — " + w(start + "_end"))
        st.caption(w(start + "_remember"))
        st.button(w(start + "_again"), on_click=quiz_restart, args=[name], key=name + "_again",
                  use_container_width=True)
        return

    question = st.session_state[name + "_questions"][number]
    st.progress(number / HOW_MANY, text=str(number + 1) + " / " + str(HOW_MANY) + "  ·  ⭐ " + str(score))
    st.markdown('<div class="chat bubble-theirs quiz-card"><div class="chat-text">'
                + html.escape(question[0]) + '</div></div>', unsafe_allow_html=True)

    last = st.session_state[name + "_last"]
    if last is None:
        left, right = st.columns(2)
        left.button(w(start + "_good"), on_click=quiz_answer, args=[name, "good"], key=name + "_good",
                    use_container_width=True)
        right.button(w(start + "_bad"), on_click=quiz_answer, args=[name, "bad"], key=name + "_bad",
                     use_container_width=True)
    else:
        if last == True:
            st.success("✅ " + w("quiz_right") + " " + question[2])
        else:
            st.error("❌ " + w("quiz_wrong") + " " + question[2])
        st.button(w("quiz_next"), on_click=quiz_next, args=[name], key=name + "_next",
                  type="primary", use_container_width=True)
