# life.py - Life Online (my game)
# There are 10 problems that happen online. For each one, you choose what to do.
# There is no age limit: anyone can play, from children to grandparents.
# Your choices change 4 meters: Kindness, Wellbeing, Safety, Reputation.
#
# The AI writes a new story every time.
# If there is no AI, I use my own backup stories (written below).

import io
import random
import streamlit as st
from PIL import Image, ImageDraw

import safety
import ai_helper
import ui
import features      # for the font of my results card
from words import w

# A colour for each meter
METER_COLORS = {"kindness": "#E8A33D", "wellbeing": "#8E6CCF",
                "safety": "#3B6FD8", "reputation": "#2E8B57"}

HOW_MANY = 10   # how many problems in one game


# ---------- The 10 problems ----------

TOPICS = {
    1: "playing an online game and a stranger starts chatting in a friendly way",
    2: "a group chat where someone posts a 'funny' photo of another person",
    3: "a friend asks for your password",
    4: "a scary forward or rumour that may be fake news",
    5: "a friend keeps posting sad messages and seems to be struggling",
    6: "watching someone get bullied in the comments of their post",
    7: "wanting more likes and scrolling too late at night",
    8: "an AI-edited fake photo of someone spreading around",
    9: "a message saying you won a prize and asking for your OTP",
    10: "thinking about your old posts (digital footprint)",
}


# ---------- My instructions for the AI ----------

GAME_PROMPT = """
You write ONE event for "Life Online", a learning game for people of all ages (it must be safe for children)
about online safety, kindness and wellbeing.

Write a short situation (2-3 sentences, using "you") about the topic, set in everyday life in India.
Do NOT mention the player's age. It must make sense for anyone, from a child to a grandparent.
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
    1: ["A new 'friend' in the game",
        "While playing an online game, a player you don't know says you're really good and asks where you live.",
        [["Don't tell them, and tell someone you trust", "Together you block and report them.", "Never share personal details with strangers online.", 0, 5, 15, 5],
         ["Tell them your area", "They start asking more personal questions. It feels uncomfortable.", "Small details can help strangers find you.", 0, -5, -15, 0],
         ["Ignore them and keep playing", "They keep messaging, but you don't reply.", "Ignoring is okay, but reporting is even better.", 0, 0, 5, 0]]],
    2: ["The 'funny' photo",
        "Someone posts an embarrassing photo of Arjun in a group chat. Everyone sends laughing emojis.",
        [["Message Arjun to check on him", "Arjun says thanks. He felt alone. The photo gets deleted after you ask.", "One kind message can change someone's day.", 15, 5, 0, 10],
         ["Send a laughing emoji too", "Arjun leaves the group. You feel bad later.", "Joining in makes the hurt bigger.", -15, -5, 0, -10],
         ["Stay silent", "Nothing changes. Arjun stops talking to everyone.", "Silence can feel like agreeing.", 0, -5, 0, 0]]],
    3: ["Password, please?",
        "A close friend asks for your password 'so we can share games'.",
        [["Say no kindly and explain why", "Your friend understands. Your account stays yours.", "Passwords are private, even from close friends.", 5, 0, 15, 5],
         ["Share it, they're your close friend", "Later, someone posts from your account as a 'prank'.", "Shared passwords can lead to trouble.", 0, -10, -15, -10],
         ["Share it, then change it later", "You forget to change it for a month.", "Better not to share at all.", 0, 0, -5, 0]]],
    4: ["Breaking news?!",
        "A forward says schools and offices will close for a month because of a 'new virus'. It says 'SHARE BEFORE IT'S DELETED!'",
        [["Check a trusted news website first", "It's fake. You tell your group and they thank you.", "Pause and check before you share.", 5, 5, 10, 10],
         ["Forward it to every group", "Families panic. Later it's proven fake.", "Fake news spreads fast and worries people.", -5, -5, -5, -15],
         ["Don't share, but don't say anything", "It keeps spreading in other groups.", "Not sharing is good. Correcting it is better.", 0, 0, 5, 0]]],
    5: ["A friend who is struggling",
        "Your friend Meera keeps posting sad songs and wrote 'what's the point anymore'.",
        [["Talk to her and tell a trusted adult", "Meera gets support. She thanks you later.", "Telling a trusted adult is caring, not snitching.", 15, 5, 10, 10],
         ["Send a heart emoji", "Meera feels a bit seen, but still alone.", "Small support is good, but real help matters more.", 5, 0, 0, 0],
         ["Scroll past, it's probably nothing", "Meera stops posting. You keep wondering if she's okay.", "Never ignore signs that someone is struggling.", -10, -10, -5, 0]]],
    6: ["The comment section",
        "Someone you know posts a dance video. The comments are full of mean jokes.",
        [["Post a kind comment and report the mean ones", "Others follow you. The mean comments get removed.", "Bystanders can change the mood.", 15, 5, 5, 15],
         ["Like a mean comment", "They see your name. Things get awkward.", "A 'like' is also a message.", -15, -5, 0, -10],
         ["Do nothing", "They delete the video, upset.", "Doing nothing lets bullying win.", 0, -5, 0, 0]]],
    7: ["Just one more scroll",
        "It's 1 a.m. You posted a photo and keep checking the likes. You have an important day tomorrow.",
        [["Put the phone away and sleep", "You do well the next day and feel fresh.", "You are worth more than likes.", 0, 15, 5, 5],
         ["Keep scrolling until 3 a.m.", "You're tired and do badly the next day.", "Late-night scrolling hurts sleep and mood.", 0, -15, 0, -5],
         ["Delete the photo, it has 'too few' likes", "You feel worse about yourself.", "Comparing likes is a trap.", 0, -10, 0, 0]]],
    8: ["Fake photo",
        "An AI-edited photo of someone you know doing something embarrassing is spreading. It looks real.",
        [["Don't share it, and report it", "It gets taken down, and people find out it was fake.", "Fake photos can really hurt real people.", 15, 5, 10, 10],
         ["Share it, everyone already has", "They are very hurt, and you get into trouble.", "Sharing a fake makes you part of the harm.", -15, -5, -10, -15],
         ["Tell friends it's probably fake", "Some stop sharing, but it keeps going.", "Speaking up helps. Reporting helps more.", 5, 0, 5, 5]]],
    9: ["You won a prize?",
        "A message says 'Congratulations! You won a free phone. Send the OTP you just received to claim it.'",
        [["Don't reply, and show someone you trust", "They confirm it's a scam. You block and report it.", "Never share an OTP with anyone.", 0, 5, 15, 5],
         ["Send the OTP", "Your account is taken over and money is stolen.", "An OTP is a key to your account.", 0, -10, -15, -10],
         ["Ask them for more details", "They keep pressuring you to hurry.", "Scammers rush you. Stop and check.", 0, 0, -5, 0]]],
    10: ["Your digital footprint",
         "You're applying for something important. You remember old posts you shared a long time ago.",
         [["Look through and clean up old posts", "Your profile now shows who you really are.", "The internet remembers. Take care of your footprint.", 0, 5, 10, 15],
          ["Leave everything as it is", "Someone asks you about an old comment of yours.", "Old posts can follow you.", 0, -5, 0, -10],
          ["Make your accounts private", "Safer, but some things were already shared.", "Privacy settings help, but think before you post.", 0, 0, 10, 5]]],
}

METERS = ["kindness", "wellbeing", "safety", "reputation"]
METER_NAMES = {"kindness": "💛 Kindness", "wellbeing": "🧠 Wellbeing",
               "safety": "🛡️ Safety", "reputation": "⭐ Reputation"}


# ---------- Helper functions ----------

def backup_event(number):
    # Turns my backup story into the same shape as the AI's answer.
    story = BACKUP[number]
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


def get_event(number, api_key):
    # Asks the AI for this problem's story. If that fails, uses my backup.
    game = st.session_state["game"]

    if api_key != "":
        story_so_far = ""
        for past in game["history"]:
            story_so_far = story_so_far + "Problem " + str(past["number"]) + ": " + past["choice"] + ". "
        if story_so_far == "":
            story_so_far = "Just starting."

        question = ("Player name: " + game["name"] +
                    ". Language: " + game["language"] + ". Topic: " + TOPICS[number] +
                    ". Story so far: " + story_so_far)

        event = ai_helper.ask_ai(api_key, question, GAME_PROMPT, temperature=0.9)
        if event is not None and event_is_ok(event):
            random.shuffle(event["choices"])   # so the good choice isn't always first
            return event

    return backup_event(number)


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
    # Picks a title based on your meters.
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


# ---------- 🖼️ My results card ----------

def make_results_card(name, title, text, meters):
    # Draws a picture of my results (like the certificate in features.py) and gives back a PNG file.
    navy = (14, 20, 48)
    white = (240, 243, 250)
    grey = (150, 160, 185)
    orange = (242, 166, 90)
    picture = Image.new("RGB", (1080, 1350), navy)
    pen = ImageDraw.Draw(picture)
    font = features.font

    # The title has an emoji at the start (like "🌟 Digital Hero"). My font can't draw emojis,
    # so I only keep the words after the first space.
    words_only = title
    if " " in title:
        words_only = title.split(" ", 1)[1]

    # anchor="mm" puts the MIDDLE of the text at that point, so it's centred
    pen.text((540, 110), "LIFE ONLINE  -  MY RESULTS", font=font(40), fill=orange, anchor="mm")
    pen.text((540, 230), name, font=font(70), fill=white, anchor="mm")
    pen.text((540, 330), words_only, font=font(78), fill=orange, anchor="mm")
    pen.text((540, 420), text, font=font(30), fill=grey, anchor="mm")

    # The 4 meters as coloured bars
    top = 520
    for meter in METERS:
        value = meters[meter]
        label = METER_NAMES[meter].split(" ", 1)[-1]   # the name without its emoji
        pen.text((140, top), label, font=font(40), fill=white, anchor="lm")
        pen.text((940, top), str(value), font=font(40), fill=white, anchor="rm")
        colour = METER_COLORS[meter]
        pen.rounded_rectangle([140, top + 40, 940, top + 80], radius=20, fill=(40, 48, 84))
        if value > 0:
            pen.rounded_rectangle([140, top + 40, 140 + 8 * value, top + 80], radius=20, fill=colour)
        top = top + 160

    pen.text((540, 1200), "Second Thought  -  Think before you act.", font=font(34), fill=orange, anchor="mm")
    pen.text((540, 1260), "second-thought-sparkx.streamlit.app", font=font(28), fill=grey, anchor="mm")

    file = io.BytesIO()
    picture.save(file, format="PNG")
    return file.getvalue()


# ---------- The game screen ----------

def game_tab(api_key):
    # ----- Start screen -----
    if "game" not in st.session_state:
        ui.card("🎮 Life Online",
                "10 problems that happen online. For each one, you choose what to do. "
                "Your choices change your Kindness, Wellbeing, Safety and Reputation. "
                "Anyone can play. Who will you become?", "dark")
        name = st.text_input("Your character's name", value="Aarav", max_chars=20)
        language = st.selectbox("Language", ["English", "Hindi", "Hinglish"])
        if st.button("▶️ Start", type="primary"):
            st.session_state["game"] = {
                "name": name,
                "language": language,
                "number": 1,   # which problem we are on (1 to 10)
                "meters": {"kindness": 50, "wellbeing": 50, "safety": 50, "reputation": 50},
                "history": [],
                "event": None,
                "picked": None,
            }
            st.rerun()
        return

    game = st.session_state["game"]
    if "number" not in game:
        # A game saved by the old version (with ages): start again
        del st.session_state["game"]
        st.rerun()

    # ----- The 4 meters (coloured bars made with HTML) -----
    bars = '<div class="meters">'
    for meter in METERS:
        value = game["meters"][meter]
        bars = bars + ('<div><div class="meter-label"><span>' + METER_NAMES[meter] + '</span><span>'
                       + str(value) + '</span></div><div class="meter-bar"><div class="meter-fill" style="width:'
                       + str(value) + '%;background:' + METER_COLORS[meter] + '"></div></div></div>')
    bars = bars + '</div>'
    st.markdown(bars, unsafe_allow_html=True)

    # ----- The ending (after all 10 problems) -----
    if game["number"] > HOW_MANY:
        title, text = get_ending(game["meters"])
        # The page runs again after every click, so the balloons only fly the first time
        if game.get("party_done") != True:
            st.balloons()
            game["party_done"] = True
        ui.card(game["name"] + ": " + title, text, "dark")

        # 🖼️ My results card: a picture to save and share
        st.markdown("#### " + w("card_title"))
        picture = make_results_card(game["name"], title, text, game["meters"])
        st.image(picture, use_container_width=True)
        st.download_button(w("card_download"), picture, file_name="my_life_online_results.png",
                           mime="image/png", use_container_width=True)

        st.markdown("#### 📖 Your story")
        for past in game["history"]:
            st.write("**Problem " + str(past["number"]) + ", " + past["title"] + ":** " + past["choice"])
        if st.button("🔁 Play again", type="primary"):
            del st.session_state["game"]
            st.rerun()
        return

    # ----- This problem's story -----
    st.progress((game["number"] - 1) / HOW_MANY,
                text="Problem " + str(game["number"]) + " of " + str(HOW_MANY))

    if game["event"] is None:
        with st.spinner("Writing the next problem..."):
            game["event"] = get_event(game["number"], api_key)

    event = game["event"]
    st.markdown('<div class="year">🧩 ' + game["name"] + ', problem ' + str(game["number"]) + '</div>',
                unsafe_allow_html=True)
    ui.card(event["title"], event["scenario"], "dark")

    if game["picked"] is None:
        st.caption("What do you do?")
        # Show the 3 choices as buttons
        for i in range(3):
            choice = event["choices"][i]
            if st.button(choice["text"], key="choice" + str(game["number"]) + "_" + str(i), use_container_width=True):
                game["picked"] = i

                # Change the meters (they must stay between 0 and 100)
                for meter in METERS:
                    new_value = game["meters"][meter] + to_number(choice.get(meter, 0))
                    if new_value > 100:
                        new_value = 100
                    if new_value < 0:
                        new_value = 0
                    game["meters"][meter] = new_value

                game["history"].append({"number": game["number"], "title": event["title"], "choice": choice["text"]})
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

        if st.button("⏭️ Next problem", type="primary"):
            game["number"] = game["number"] + 1
            game["event"] = None
            game["picked"] = None
            st.rerun()

    st.caption("If anything like this happens in real life, talk to a trusted adult. "
               "Tele-MANAS 14416 · Childline 1098")
