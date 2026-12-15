# extras.py
# The extra parts of Second Thought:
#   - my stats (for the weekly report and badges), saved only on this device
#   - Spot the Hurt quiz
#   - the daily challenge
#   - the calm-down breathing circle
#   - "Am I being cyberbullied?" checklist
#   - how to report or block on different apps
#   - slang of the week, and a class activity for teachers

import datetime
import html
import streamlit as st
from words import w


# ---------- My stats (saved in a cookie on THIS device, never on a server) ----------
# Only numbers are saved, never messages.
# "w_" means "this week". The week ones start again at 0 every Monday.
STAT_NAMES = ["checked", "kinder", "fake", "scam", "shots", "hindi", "quiz_best",
              "w_checked", "w_kinder", "w_fake"]


def this_week():
    # Gives a name for this week, like "2026w50"
    year, week, day = datetime.date.today().isocalendar()
    return str(year) + "w" + str(week)


def load_stats():
    # Reads my stats from the cookie. The cookie looks like "checked:12/kinder:5/week:2026w50"
    stats = {}
    for name in STAT_NAMES:
        stats[name] = 0
    stats["week"] = this_week()
    saved_week = ""

    saved = st.context.cookies.get("secondthought_stats", "")
    for part in saved.split("/"):
        if ":" not in part:
            continue
        name = part.split(":")[0]
        value = part.split(":")[1]
        if name == "week":
            saved_week = value
        elif name in STAT_NAMES:
            try:
                stats[name] = max(0, int(value))
            except Exception:
                stats[name] = 0

    # A new week started, so the weekly numbers start again
    if saved_week != stats["week"]:
        stats["w_checked"] = 0
        stats["w_kinder"] = 0
        stats["w_fake"] = 0
    return stats


def stats_text():
    # Turns my stats back into the cookie text
    stats = st.session_state["stats"]
    parts = []
    for name in STAT_NAMES:
        parts.append(name + ":" + str(stats[name]))
    parts.append("week:" + stats["week"])
    return "/".join(parts)


def add_stat(name):
    # Adds 1 to a stat, and to its "this week" stat if there is one
    stats = st.session_state["stats"]
    stats[name] = stats[name] + 1
    if "w_" + name in stats:
        stats["w_" + name] = stats["w_" + name] + 1


def looks_hindi(message):
    # True if the message is in Hindi letters, or uses common Hinglish words
    for letter in message:
        if "ऀ" <= letter <= "ॿ":   # the Devanagari letters (Hindi is written in these)
            return True
    for word in message.lower().split():
        if word in ["hai", "kya", "tu", "tum", "nahi", "kyun", "yaar", "bhai", "mujhe", "tera", "mera"]:
            return True
    return False


# ---------- Badges ----------
# [emoji, name, what you need to do, which stat, how many]
SPECIAL_BADGES = [
    ["🔎", "First Check", "check 1 message", "checked", 1],
    ["🕵️", "Rumour Buster", "spot 3 rumours", "fake", 3],
    ["🎣", "Scam Spotter", "spot 2 scams", "scam", 2],
    ["🦸", "Upstander", "check 3 chat screenshots", "shots", 3],
    ["🗣️", "Bilingual", "check a Hindi or Hinglish message", "hindi", 1],
    ["🧠", "Quiz Master", "get 10/10 in Spot the Hurt", "quiz_best", 10],
    ["💯", "Kindness Pro", "check 25 messages", "checked", 25],
]


def show_special_badges():
    stats = st.session_state["stats"]
    for badge in SPECIAL_BADGES:
        if stats[badge[3]] >= badge[4]:
            st.markdown(badge[0] + " **" + badge[1] + "**")
        else:
            st.caption("🔒 " + badge[1] + " (" + badge[2] + ")")


# ---------- Weekly kindness report ----------

def weekly_report(streak):
    stats = st.session_state["stats"]
    st.subheader(w("report_title"))
    st.caption(w("report_note"))

    tiles = [
        ["🔎", stats["w_checked"], w("report_checked")],
        ["🌱", stats["w_kinder"], w("report_kinder")],
        ["🕵️", stats["w_fake"], w("report_fake")],
        ["🔥", streak, w("report_streak")],
    ]
    boxes = ""
    for tile in tiles:
        boxes = (boxes + '<div class="tile"><div class="tile-emoji">' + tile[0] + '</div>'
                 + '<div class="tile-number">' + str(tile[1]) + '</div>'
                 + '<div class="tile-label">' + html.escape(tile[2]) + '</div></div>')
    st.markdown('<div class="tiles">' + boxes + '</div>', unsafe_allow_html=True)

    # A little message that changes with how the week went
    if stats["w_checked"] == 0:
        st.info(w("report_empty"))
    elif stats["w_kinder"] > 0:
        st.success(w("report_great").replace("{n}", str(stats["w_kinder"])))
    else:
        st.info(w("report_ok"))


# ---------- Daily challenge ----------
CHALLENGES = [
    "Send one friend a real compliment today.",
    "Do not reply to anyone while you are angry. Wait 10 minutes first.",
    "Say thank you to someone online who helped you.",
    "Before you forward anything, check whether it is true.",
    "Include someone who is often left out in a game or a group chat.",
    "Post one positive comment on a friend's post.",
    "If you see a mean comment, report it instead of laughing.",
    "Check one message with Second Thought before you send it.",
    "Tell a family member one thing you learned about staying safe online.",
    "Take a 1-hour break from your phone and do something you love.",
    "Say sorry to someone if you were rude to them online.",
    "Cheer for a teammate, even if you lost the match.",
    "Ask a quiet friend how they are really feeling.",
    "Unfollow or mute one account that makes you feel bad about yourself.",
]


def todays_challenge():
    # The same challenge for everyone all day, and a new one tomorrow
    number = datetime.date.today().toordinal() % len(CHALLENGES)
    return CHALLENGES[number]


def finish_challenge():
    # Runs when "I did it!" is tapped: +1 streak, once a day
    st.session_state["challenge_day"] = str(datetime.date.today())
    st.session_state["streak"] = st.session_state["streak"] + 1
    st.session_state["challenge_party"] = True


def daily_challenge():
    st.subheader(w("challenge_title"))
    done = (st.session_state.get("challenge_day") == str(datetime.date.today()))
    st.markdown('<div class="card card-dark"><div class="card-title">🎯 ' + w("challenge_today") + '</div>'
                + '<div class="card-text">' + html.escape(todays_challenge()) + '</div></div>',
                unsafe_allow_html=True)
    if done:
        st.success(w("challenge_done"))
    else:
        st.button(w("challenge_button"), on_click=finish_challenge, type="primary", use_container_width=True)
    if st.session_state.get("challenge_party") == True:
        st.balloons()
        st.session_state["challenge_party"] = False


# ---------- Spot the Hurt quiz ----------
# [message, the right answer, why]
QUIZ = [
    ["you're so mid at this game lol", "hurtful", "\"Mid\" means boring or not good. It puts someone down."],
    ["Happy birthday!! Have the best day 🎂", "kind", "A friendly birthday wish."],
    ["we made a new group, you're not in it 😂", "hurtful", "Leaving someone out on purpose, and laughing about it, hurts."],
    ["that video was so funny 💀💀", "kind", "💀 usually means \"I'm dying of laughter\". It's a joke, not an insult."],
    ["nice haircut... did you do it yourself? 🤡", "hurtful", "The clown emoji turns it into mockery."],
    ["Can you help me with the maths homework?", "kind", "Just asking for help."],
    ["go touch grass bro", "hurtful", "\"Touch grass\" tells someone they're online too much. It's used to put people down."],
    ["Don't worry about the test, you'll do better next time 💪", "kind", "Encouraging a friend."],
    ["ok boomer", "hurtful", "Used to dismiss what someone said, like they don't matter."],
    ["GG! You played really well today", "kind", "GG means \"good game\". A friendly thing to say."],
]


def quiz_answer(choice):
    # Runs when Kind or Hurtful is tapped
    question = QUIZ[st.session_state["quiz_number"]]
    st.session_state["quiz_last"] = (choice == question[1])
    if choice == question[1]:
        st.session_state["quiz_score"] = st.session_state["quiz_score"] + 1


def quiz_next():
    st.session_state["quiz_number"] = st.session_state["quiz_number"] + 1
    st.session_state["quiz_last"] = None
    # Finished all 10? Save my best score (for the Quiz Master badge)
    if st.session_state["quiz_number"] == len(QUIZ):
        stats = st.session_state["stats"]
        stats["quiz_best"] = max(stats["quiz_best"], st.session_state["quiz_score"])
        st.session_state["quiz_party"] = True   # balloons are allowed ONE time


def quiz_restart():
    st.session_state["quiz_number"] = 0
    st.session_state["quiz_score"] = 0
    st.session_state["quiz_last"] = None


def spot_the_hurt():
    st.subheader("🃏 Spot the Hurt")
    st.caption(w("quiz_intro"))
    if "quiz_number" not in st.session_state:
        quiz_restart()

    number = st.session_state["quiz_number"]
    score = st.session_state["quiz_score"]

    # The end of the quiz
    if number >= len(QUIZ):
        if score == len(QUIZ):
            if st.session_state.get("quiz_party") == True:
                st.balloons()
                st.session_state["quiz_party"] = False
            st.success("🧠 " + str(score) + "/" + str(len(QUIZ)) + " — " + w("quiz_perfect"))
        else:
            st.info("⭐ " + str(score) + "/" + str(len(QUIZ)) + " — " + w("quiz_end"))
        st.button(w("quiz_again"), on_click=quiz_restart, use_container_width=True)
        return

    question = QUIZ[number]
    st.progress(number / len(QUIZ), text=str(number + 1) + " / " + str(len(QUIZ)) + "  ·  ⭐ " + str(score))
    st.markdown('<div class="chat bubble-theirs quiz-card"><div class="chat-text">'
                + html.escape(question[0]) + '</div></div>', unsafe_allow_html=True)

    last = st.session_state["quiz_last"]
    if last is None:
        left, right = st.columns(2)
        left.button("😊 " + w("quiz_kind"), on_click=quiz_answer, args=["kind"], use_container_width=True)
        right.button("😡 " + w("quiz_hurtful"), on_click=quiz_answer, args=["hurtful"], use_container_width=True)
    else:
        if last == True:
            st.success("✅ " + w("quiz_right") + " " + question[2])
        else:
            st.error("❌ " + w("quiz_wrong") + " " + question[2])
        st.button(w("quiz_next"), on_click=quiz_next, type="primary", use_container_width=True)


# ---------- Calm-down breathing circle ----------

def calm_down():
    # A circle that grows (breathe in) and shrinks (breathe out), 3 times = 30 seconds.
    # style.css makes it move. No AI, no internet needed.
    st.markdown(
        '<div class="calm">'
        + '<div class="calm-circle"></div>'
        + '<div class="calm-words">'
        + '<span class="calm-in">' + w("calm_in") + '</span>'
        + '<span class="calm-hold">' + w("calm_hold") + '</span>'
        + '<span class="calm-out">' + w("calm_out") + '</span>'
        + '</div>'
        + '<div class="calm-done">' + w("calm_done") + '</div>'
        + '</div>',
        unsafe_allow_html=True,
    )


def calm_button(key):
    # A button that shows the breathing circle when it's tapped
    if st.button(w("calm_button"), key=key, use_container_width=True):
        calm_down()


# ---------- "Am I being cyberbullied?" checklist ----------
CHECKLIST = [
    "Has someone sent you mean messages more than once?",
    "Have people shared embarrassing photos or videos of you?",
    "Have you been left out of a group on purpose, again and again?",
    "Has someone pretended to be you, or made a fake account about you?",
    "Do you feel scared or sad when you open your phone?",
]


def bully_checklist():
    st.subheader(w("checklist_title"))
    st.caption(w("checklist_intro"))
    yes = 0
    for i in range(len(CHECKLIST)):
        if st.checkbox(CHECKLIST[i], key="check" + str(i)):
            yes = yes + 1

    if yes == 0:
        return
    if yes == 1:
        st.markdown('<div class="card card-warn"><div class="card-title">💛 ' + w("checklist_one_title")
                    + '</div><div class="card-text">' + w("checklist_one") + '</div></div>',
                    unsafe_allow_html=True)
    else:
        st.markdown('<div class="card card-help"><div class="card-title">💙 ' + w("checklist_many_title")
                    + '</div><div class="card-text">' + w("checklist_many") + '</div></div>',
                    unsafe_allow_html=True)


# ---------- How to report or block ----------
# These steps are simple on purpose. Apps change their buttons sometimes,
# so if a button has moved, look for "..." or the person's name.
REPORT_STEPS = {
    "Instagram": ["Open the person's profile (or press and hold the comment or message).",
                  "Tap the three dots ⋯ at the top right.",
                  "Tap **Report**, then choose why. Or tap **Block**.",
                  "Instagram does not tell the person that you reported them."],
    "WhatsApp": ["Open the chat with that person.",
                 "Tap their name at the top.",
                 "Scroll down and tap **Block** or **Report**.",
                 "In a group, you can also tap **Exit group**."],
    "Snapchat": ["Press and hold on the person's name.",
                 "Tap **Manage Friendship**.",
                 "Tap **Report** or **Block**."],
    "YouTube": ["Tap the three dots ⋮ next to the comment or video.",
                "Tap **Report**, then choose why.",
                "To stop someone commenting on your videos, tap their name and **Block**."],
    "Online games (BGMI, Free Fire...)": ["Open the player list or the scoreboard after the match.",
                                          "Tap the player's name.",
                                          "Tap **Report**, and choose \"abusive chat\" or \"harassment\".",
                                          "You can also mute voice and text chat in the settings."],
}


def report_helper():
    st.subheader(w("report_help_title"))
    app_name = st.selectbox(w("report_which_app"), list(REPORT_STEPS.keys()))
    steps = REPORT_STEPS[app_name]
    for i in range(len(steps)):
        st.markdown(str(i + 1) + ". " + steps[i])
    st.caption(w("report_tip"))


# ---------- Slang of the week ----------
# [word, what it means, example]
SLANG_OF_THE_WEEK = [
    ["rizz", "charm, being good at talking to people", "\"He has so much rizz.\""],
    ["mid", "boring, not good (often used to put someone down)", "\"That song is mid.\""],
    ["NPC", "someone who acts like a background game character, with no thoughts of their own (an insult)", "\"Bro is such an NPC.\""],
    ["delulu", "short for delusional: believing something that isn't real", "\"She thinks she'll win, she's delulu.\""],
    ["ratio", "when a reply gets more likes than the post, to show people disagree with it", "\"L + ratio.\""],
    ["aura", "how cool someone seems; \"minus aura\" means they did something embarrassing", "\"That was minus 1000 aura.\""],
    ["cooked", "in big trouble, or doing very badly", "\"I didn't study, I'm cooked.\""],
    ["touch grass", "go outside, you're online too much (used to put people down)", "\"Go touch grass.\""],
    ["no cap", "no lie, for real", "\"That was the best match, no cap.\""],
    ["ick", "something that suddenly makes you dislike someone", "\"Chewing loudly is my ick.\""],
]


def slang_of_the_week():
    year, week, day = datetime.date.today().isocalendar()
    slang = SLANG_OF_THE_WEEK[week % len(SLANG_OF_THE_WEEK)]
    st.markdown('<div class="card card-dark"><div class="card-title">🔤 ' + w("slang_week") + ': "'
                + html.escape(slang[0]) + '"</div><div class="card-text"><b>' + w("slang_means") + ':</b> '
                + html.escape(slang[1]) + '<br><b>' + w("slang_example") + ':</b> '
                + html.escape(slang[2]) + '</div></div>', unsafe_allow_html=True)


# ---------- A class activity for teachers ----------
TEACHER_PLAN = """
**⏱️ 15 minutes · Ages 11–14 · Needs: a projector and Second Thought**

**1. Warm-up (3 min)**
Ask: *"Have you ever sent a message that came out wrong?"* Let 2–3 students share (no names of others).

**2. Spot the Hurt (4 min)**
Open the 🎮 Play tab and do the Spot the Hurt quiz together. Students vote Kind 😊 or Hurtful 😡 with their thumbs.

**3. Fix the message (5 min)**
In ✉️ Check, try the 😠 Mean and 💀 Gen Z examples. Read the "How they might feel" card aloud.
Ask: *"Which kinder version would YOU actually send?"* Try the different tones.

**4. Be an upstander (3 min)**
Open 🛟 Help and read the report steps for one app. Ask: *"If you saw this happening to a friend, what would you do?"*

**Discussion questions**
- Why can a joke hurt even if you didn't mean it?
- What's the difference between a bystander and an upstander?
- Who are the trusted adults you could talk to?

*Privacy: Second Thought does not store any messages. They are sent to Groq, the company that runs the AI, only to be checked.*
"""


def teacher_mode():
    with st.expander(w("teacher_title")):
        st.markdown(TEACHER_PLAN)
