# life.py - Life Online (my game)
# You grow up online from age 10 to 18.
# Every year something happens online, and you choose what to do.
# Your choices change 4 meters: Kindness, Wellbeing, Safety, Reputation.
#
# The AI writes a new story every time.
# If there is no AI, I use my own backup stories (written below).

import random
import streamlit as st

import safety
import ai_helper
import ui

# A colour for each meter
METER_COLORS = {"kindness": "#E8A33D", "wellbeing": "#8E6CCF",
                "safety": "#3B6FD8", "reputation": "#2E8B57"}


# ---------- What happens at each age ----------

TOPICS = {
    10: "playing an online game and a stranger starts chatting in a friendly way",
    11: "a class group chat where someone posts a 'funny' photo of a classmate",
    12: "getting a first phone, and a friend asks for your password",
    13: "a scary forward or rumour that may be fake news",
    14: "a friend keeps posting sad messages and seems to be struggling",
    15: "watching a classmate get bullied in the comments of their post",
    16: "wanting more likes and scrolling too late at night",
    17: "an AI-edited fake photo of someone spreading around school",
    18: "leaving school, and thinking about your old posts (digital footprint)",
}


# ---------- My instructions for the AI ----------

GAME_PROMPT = """
You write ONE event for "Life Online", a learning game for people of all ages (it must be safe for children)
about online safety, kindness and wellbeing.

Write a short situation (2-3 sentences, using "you") about the topic,
for a player of the given age, in an Indian school.
Use the story so far to connect the events.

Then give EXACTLY 3 choices: one good, one risky or unkind, one in-between.
For each choice write what happens, a one-line lesson, and how the 4 meters
change (numbers from -15 to 15).

Answer in JSON like this:
{
  "title": "short title",
  "scenario": "what is happening",
  "choices": [
    {"text": "what you could do", "outcome": "what happens", "lesson": "the lesson",
     "kindness": 10, "wellbeing": 5, "safety": 0, "reputation": 5}
  ]
}

Rules: suitable for kids, no violence, no mean words, never make the bad choice
look cool. If someone is struggling, the best choice includes telling a trusted adult.
Write everything in the language the player chose.
"""


# ---------- My backup stories (used when there is no AI) ----------
# Each choice is: [what you do, what happens, lesson, kindness, wellbeing, safety, reputation]

BACKUP = {
    10: ["A new 'friend' in the game",
         "While playing an online game, a player you don't know says you're really good and asks which school you go to.",
         [["Don't tell them, and tell a parent", "Your parent helps you block and report them.", "Never share personal details with strangers online.", 0, 5, 15, 5],
          ["Tell them your school name", "They start asking more personal questions. It feels uncomfortable.", "Small details can help strangers find you.", 0, -5, -15, 0],
          ["Ignore them and keep playing", "They keep messaging, but you don't reply.", "Ignoring is okay, but reporting is even better.", 0, 0, 5, 0]]],
    11: ["The 'funny' photo",
         "Someone posts an embarrassing photo of Arjun in the class group chat. Everyone sends laughing emojis.",
         [["Message Arjun to check on him", "Arjun says thanks. He felt alone. The photo gets deleted after you ask.", "One kind message can change someone's day.", 15, 5, 0, 10],
          ["Send a laughing emoji too", "Arjun leaves the group. You feel bad later.", "Joining in makes the hurt bigger.", -15, -5, 0, -10],
          ["Stay silent", "Nothing changes. Arjun doesn't come to school the next day.", "Silence can feel like agreeing.", 0, -5, 0, 0]]],
    12: ["Password, please?",
         "You just got your first phone! Your best friend asks for your password 'so we can share games'.",
         [["Say no kindly and explain why", "Your friend understands. Your account stays yours.", "Passwords are private, even from best friends.", 5, 0, 15, 5],
          ["Share it, they're your best friend", "Later, someone posts from your account as a 'prank'.", "Shared passwords can lead to trouble.", 0, -10, -15, -10],
          ["Share it, then change it later", "You forget to change it for a month.", "Better not to share at all.", 0, 0, -5, 0]]],
    13: ["Breaking news?!",
         "A forward says schools will close for a month because of a 'new virus'. It says 'SHARE BEFORE IT'S DELETED!'",
         [["Check a trusted news website first", "It's fake. You tell your group and they thank you.", "Pause and check before you share.", 5, 5, 10, 10],
          ["Forward it to every group", "Parents panic. Later it's proven fake.", "Fake news spreads fast and worries people.", -5, -5, -5, -15],
          ["Don't share, but don't say anything", "It keeps spreading in other groups.", "Not sharing is good. Correcting it is better.", 0, 0, 5, 0]]],
    14: ["A friend who is struggling",
         "Your friend Meera keeps posting sad songs and wrote 'what's the point anymore'.",
         [["Talk to her and tell a trusted adult", "A teacher helps Meera get support. She thanks you later.", "Telling an adult is caring, not snitching.", 15, 5, 10, 10],
          ["Send a heart emoji", "Meera feels a bit seen, but still alone.", "Small support is good, but real help matters more.", 5, 0, 0, 0],
          ["Scroll past, it's probably nothing", "Meera stops posting. You keep wondering if she's okay.", "Never ignore signs that someone is struggling.", -10, -10, -5, 0]]],
    15: ["The comment section",
         "A classmate posts a dance video. The comments are full of mean jokes.",
         [["Post a kind comment and report the mean ones", "Others follow you. The mean comments get removed.", "Bystanders can change the mood.", 15, 5, 5, 15],
          ["Like a mean comment", "Your classmate sees your name. Things get awkward.", "A 'like' is also a message.", -15, -5, 0, -10],
          ["Do nothing", "Your classmate deletes the video, upset.", "Doing nothing lets bullying win.", 0, -5, 0, 0]]],
    16: ["Just one more scroll",
         "It's 1 a.m. You posted a photo and keep checking the likes. You have a test tomorrow.",
         [["Put the phone away and sleep", "You do well in the test and feel fresh.", "You are worth more than likes.", 0, 15, 5, 5],
          ["Keep scrolling until 3 a.m.", "You're tired and do badly in the test.", "Late-night scrolling hurts sleep and mood.", 0, -15, 0, -5],
          ["Delete the photo, it has 'too few' likes", "You feel worse about yourself.", "Comparing likes is a trap.", 0, -10, 0, 0]]],
    17: ["Fake photo",
         "An AI-edited photo of a classmate doing something embarrassing is spreading. It looks real.",
         [["Don't share it, and tell a teacher", "The school takes it down and finds who made it.", "Fake photos can really hurt real people.", 15, 5, 10, 10],
          ["Share it, everyone already has", "Your classmate is very hurt. You get called to the principal.", "Sharing a fake makes you part of the harm.", -15, -5, -10, -15],
          ["Tell friends it's probably fake", "Some stop sharing, but it keeps going.", "Speaking up helps. Reporting helps more.", 5, 0, 5, 5]]],
    18: ["Your digital footprint",
         "You're applying to colleges. You remember old posts from when you were younger.",
         [["Look through and clean up old posts", "Your profile now shows who you really are.", "The internet remembers. Take care of your footprint.", 0, 5, 10, 15],
          ["Leave everything as it is", "An interviewer asks about an old comment of yours.", "Old posts can follow you.", 0, -5, 0, -10],
          ["Make your accounts private", "Safer, but some things were already shared.", "Privacy settings help, but think before you post.", 0, 0, 10, 5]]],
}

METERS = ["kindness", "wellbeing", "safety", "reputation"]
METER_NAMES = {"kindness": "💛 Kindness", "wellbeing": "🧠 Wellbeing",
               "safety": "🛡️ Safety", "reputation": "⭐ Reputation"}


# ---------- Helper functions ----------

def backup_event(age):
    # Turns my backup story into the same shape as the AI's answer.
    story = BACKUP[age]
    choices = []
    for c in story[2]:
        choices.append({"text": c[0], "outcome": c[1], "lesson": c[2],
                        "kindness": c[3], "wellbeing": c[4], "safety": c[5], "reputation": c[6]})
    random.shuffle(choices)   # mix up the order so the good choice isn't always first
    return {"title": story[0], "scenario": story[1], "choices": choices}


def event_is_ok(event):
    # Checks the AI's story: it must have 3 choices and no mean words.
    if "title" not in event or "scenario" not in event or "choices" not in event:
        return False
    if len(event["choices"]) != 3:
        return False

    all_text = event["title"] + " " + event["scenario"]
    for choice in event["choices"]:
        if "text" not in choice or "outcome" not in choice or "lesson" not in choice:
            return False
        all_text = all_text + " " + choice["text"] + " " + choice["outcome"] + " " + choice["lesson"]

    return safety.is_safe_to_show(all_text)


def get_event(age, api_key):
    # Asks the AI for this year's story. If that fails, uses my backup.
    game = st.session_state["game"]

    if api_key != "":
        story_so_far = ""
        for past in game["history"]:
            story_so_far = story_so_far + "Age " + str(past["age"]) + ": " + past["choice"] + ". "
        if story_so_far == "":
            story_so_far = "Just starting."

        question = ("Player name: " + game["name"] + ". Age: " + str(age) +
                    ". Language: " + game["language"] + ". Topic: " + TOPICS[age] +
                    ". Story so far: " + story_so_far)

        event = ai_helper.ask_ai(api_key, question, GAME_PROMPT, temperature=0.9)
        if event is not None and event_is_ok(event):
            random.shuffle(event["choices"])   # so the good choice isn't always first
            return event

    return backup_event(age)


def to_number(value):
    # The AI might send "10" as text. This turns it into a number from -15 to 15.
    try:
        number = int(value)
    except Exception:
        number = 0
    if number > 15:
        number = 15
    if number < -15:
        number = -15
    return number


def get_ending(meters):
    # Picks a title for your life based on your meters.
    total = 0
    for meter in METERS:
        total = total + meters[meter]
    average = total / 4

    if average >= 75:
        return "🌟 Digital Hero", "You made the internet a better place for everyone around you."
    if average < 40:
        return "🌧️ Rough Ride", "Online life was hard. Every day is a new chance to choose differently."

    # Find your best meter
    best = "kindness"
    for meter in METERS:
        if meters[meter] > meters[best]:
            best = meter

    if best == "kindness":
        return "💛 The Kind Friend", "People knew they could count on you."
    if best == "wellbeing":
        return "🧠 The Balanced One", "You took good care of your mind and your time."
    if best == "safety":
        return "🛡️ The Cyber Guardian", "You kept yourself and others safe."
    return "⭐ The Role Model", "Others looked up to how you behaved online."


# ---------- The game screen ----------

def game_tab(api_key):
    # ----- Start screen -----
    if "game" not in st.session_state:
        ui.card("🎮 Life Online",
                "Grow up online from age 10 to 18. Every year something happens online, and you choose "
                "what to do. Your choices change your Kindness, Wellbeing, Safety and Reputation. "
                "Who will you become?", "dark")
        name = st.text_input("Your character's name", value="Aarav", max_chars=20)
        language = st.selectbox("Language", ["English", "Hindi", "Hinglish"])
        if st.button("▶️ Start life", type="primary"):
            st.session_state["game"] = {
                "name": name,
                "language": language,
                "age": 10,
                "meters": {"kindness": 50, "wellbeing": 50, "safety": 50, "reputation": 50},
                "history": [],
                "event": None,
                "picked": None,
            }
            st.rerun()
        return

    game = st.session_state["game"]

    # ----- The 4 meters (coloured bars made with HTML) -----
    bars = '<div class="meters">'
    for meter in METERS:
        value = game["meters"][meter]
        bars = bars + ('<div><div class="meter-label"><span>' + METER_NAMES[meter] + '</span><span>'
                       + str(value) + '</span></div><div class="meter-bar"><div class="meter-fill" style="width:'
                       + str(value) + '%;background:' + METER_COLORS[meter] + '"></div></div></div>')
    bars = bars + '</div>'
    st.markdown(bars, unsafe_allow_html=True)

    # ----- The ending (after age 18) -----
    if game["age"] > 18:
        title, text = get_ending(game["meters"])
        # The page runs again after every click, so the balloons only fly the first time
        if game.get("party_done") != True:
            st.balloons()
            game["party_done"] = True
        ui.card(game["name"] + " at 18: " + title, text, "dark")
        st.markdown("#### 📖 Your life story")
        for past in game["history"]:
            st.write("**Age " + str(past["age"]) + ", " + past["title"] + ":** " + past["choice"])
        if st.button("🔁 Live another life", type="primary"):
            del st.session_state["game"]
            st.rerun()
        return

    # ----- This year's story -----
    st.progress((game["age"] - 10) / 9, text="Age " + str(game["age"]) + " of 18")

    if game["event"] is None:
        with st.spinner("Writing your year..."):
            game["event"] = get_event(game["age"], api_key)

    event = game["event"]
    st.markdown('<div class="year">🎂 ' + game["name"] + ', age ' + str(game["age"]) + '</div>',
                unsafe_allow_html=True)
    ui.card(event["title"], event["scenario"], "dark")

    if game["picked"] is None:
        st.caption("What do you do?")
        # Show the 3 choices as buttons
        for i in range(3):
            choice = event["choices"][i]
            if st.button(choice["text"], key="choice" + str(game["age"]) + str(i), use_container_width=True):
                game["picked"] = i

                # Change the meters (they must stay between 0 and 100)
                for meter in METERS:
                    new_value = game["meters"][meter] + to_number(choice.get(meter, 0))
                    if new_value > 100:
                        new_value = 100
                    if new_value < 0:
                        new_value = 0
                    game["meters"][meter] = new_value

                game["history"].append({"age": game["age"], "title": event["title"], "choice": choice["text"]})
                st.rerun()
    else:
        # Show what happened
        choice = event["choices"][game["picked"]]
        ui.card("You chose: " + choice["text"], choice["outcome"], "info")
        ui.card("💡 Lesson", choice["lesson"], "kind")

        changes = ""
        for meter in METERS:
            number = to_number(choice.get(meter, 0))
            if number >= 0:
                changes = changes + METER_NAMES[meter] + " +" + str(number) + "   "
            else:
                changes = changes + METER_NAMES[meter] + " " + str(number) + "   "
        st.caption(changes)

        if st.button("⏭️ Next year", type="primary"):
            game["age"] = game["age"] + 1
            game["event"] = None
            game["picked"] = None
            st.rerun()

    st.caption("If anything like this happens in real life, talk to a trusted adult. "
               "Tele-MANAS 14416 · Childline 1098")
