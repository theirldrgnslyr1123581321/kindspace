# features.py
# More parts of Second Thought:
#   - 🔊 Read it aloud (the phone or browser speaks the answer)
#   - 📋 Paste & check (checks what you just copied)
#   - 📲 QR code to open Second Thought
#   - 🏆 Kindness certificate (a picture with your name)
#   - ✋ Class pledge (a teacher shows a code, the class takes a pledge, a counter grows)
#   - 📖 Story mode (short comic stories where you choose what to do)
#   - 🌱 Kindness buddy (a plant that grows with your streak)

import datetime
import html
import io
import json
import os
import random
import threading

import pandas
import qrcode
import requests
import streamlit as st
from PIL import Image, ImageDraw, ImageFont

import safety
from words import w

# The address of my website
SITE = "https://second-thought-sparkx.streamlit.app"
# My QR codes open this clean version: "embed=true" hides Streamlit's logo and my GitHub picture
QR_SITE = SITE + "/?embed=true"


# ---------- Small helper for my JavaScript buttons ----------

def js_text(text):
    # Makes text safe to put inside JavaScript.
    # json.dumps adds quotes and escapes things like " and new lines.
    # "</" is changed so the text can never close my <script> early.
    return json.dumps(text).replace("</", "<\\/")


def speech_language():
    # The language the voice should speak in (India versions)
    lang = st.session_state.get("lang", "en")
    if lang == "hi":
        return "hi-IN"
    return "en-IN"


# ---------- 🔊 Read it aloud ----------
# Browsers have a free voice built in (speechSynthesis), so no AI is needed.
# Inside my Android app, I use the phone's own voice instead (SecondThoughtApp.speak),
# because Android's web view can't always speak by itself.

def read_aloud(text, key):
    if text.strip() == "":
        return
    st.html(
        '<button class="js-button" id="speak_' + key + '">🔊 ' + w("read_aloud") + '</button>'
        + '<script>'
        + 'document.getElementById("speak_' + key + '").onclick = function () {'
        + '  var words = ' + js_text(text) + ';'
        + '  var lang = "' + speech_language() + '";'
        + '  var phone = window.SecondThoughtApp;'   # my Android app
        + '  if (phone) { phone.speak(words, lang); return; }'
        + '  if (!window.speechSynthesis) { alert("Sorry, this browser cannot read aloud."); return; }'
        + '  speechSynthesis.cancel();'
        + '  var talk = new SpeechSynthesisUtterance(words);'
        + '  talk.lang = lang;'
        + '  talk.rate = 0.95;'
        + '  speechSynthesis.speak(talk);'
        + '};'
        + '</script>',
        unsafe_allow_javascript=True,
    )


# ---------- 📋 Paste & check ----------
# The button reads what you copied, types it into the message box, and presses Check.
# (No page reload, so nothing restarts.)
# Inside my Android app, the app gives me the copied text (SecondThoughtApp.copiedText).

def paste_button(mode):
    st.html(
        '<button class="js-button" id="paste_button">📋 ' + w("paste") + '</button>'
        + '<script>'
        # Puts the text in my message box, then presses the Check button
        + 'function putInBox(copied) {'
        + '  var box = document.querySelector(".st-key-message_box textarea");'
        + '  var setValue = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, "value").set;'
        + '  setValue.call(box, copied.slice(0, 1000));'
        + '  box.dispatchEvent(new Event("input", { bubbles: true }));'   # tells Streamlit the text changed
        + '  box.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", ctrlKey: true, bubbles: true }));'   # = Ctrl+Enter, saves it
        + '  setTimeout(function () { document.querySelector(".st-key-check_button button").click(); }, 900);'
        + '}'
        + 'document.getElementById("paste_button").onclick = async function () {'
        + '  var copied = "";'
        + '  var phone = window.SecondThoughtApp;'   # my Android app
        + '  if (phone && phone.copiedText) {'
        + '    copied = phone.copiedText();'                             # my Android app
        + '  } else if (phone) {'
        + '    phone.pasteAndCheck("' + mode + '"); return;'             # an older version of my app
        + '  } else {'
        + '    try { copied = await navigator.clipboard.readText(); }'   # a normal browser
        + '    catch (problem) { alert(' + js_text(w("paste_blocked")) + '); return; }'
        + '  }'
        + '  if (copied.trim() == "") { alert(' + js_text(w("paste_empty")) + '); return; }'
        + '  putInBox(copied);'
        + '};'
        + '</script>',
        unsafe_allow_javascript=True,
    )


# ---------- 📲 QR code ----------

@st.cache_data
def qr_picture(address):
    # Makes a QR code picture (PNG) for an address.
    # @st.cache_data means it's only made once, then remembered.
    maker = qrcode.QRCode(border=2, box_size=10)
    maker.add_data(address)
    maker.make(fit=True)
    picture = maker.make_image(fill_color="#0E1430", back_color="white")
    file = io.BytesIO()
    picture.save(file, format="PNG")
    return file.getvalue()


def share_card():
    st.subheader(w("share_title"))
    st.caption(w("share_intro"))
    left, middle, right = st.columns([1, 2, 1])
    middle.image(qr_picture(QR_SITE), use_container_width=True)
    st.caption("🔗 " + SITE.replace("https://", ""))


# ---------- 🏆 Kindness certificate ----------
CERTIFICATE_STREAK = 5   # how many kind choices you need


def font(size):
    # Pillow's own font, in the size I want (works on any computer, no font file needed)
    try:
        return ImageFont.load_default(size=size)
    except Exception:
        return ImageFont.load_default()


def make_certificate(name, streak):
    # Draws the certificate as a picture, line by line, and gives back a PNG file.
    navy = (14, 20, 48)
    orange = (224, 122, 46)
    picture = Image.new("RGB", (1400, 1000), (243, 238, 228))
    pen = ImageDraw.Draw(picture)

    # Two borders
    pen.rectangle([30, 30, 1370, 970], outline=orange, width=14)
    pen.rectangle([62, 62, 1338, 938], outline=navy, width=3)

    # My app icon at the top
    icon_file = os.path.join(os.path.dirname(__file__), "icon.png")
    if os.path.exists(icon_file):
        icon = Image.open(icon_file).convert("RGBA").resize((130, 130))
        picture.paste(icon, (635, 95), icon)

    # The words. anchor="mm" puts the MIDDLE of the text at that point, so it's centred.
    today = datetime.date.today().strftime("%d %B %Y")
    lines = [
        [275, "CERTIFICATE OF KINDNESS", 66, navy],
        [370, "This is to certify that", 34, navy],
        [470, name, 84, orange],
        [575, "made " + str(streak) + " kind choices online with Second Thought", 38, navy],
        [630, "and always thinks before sending.", 38, navy],
        [760, today, 30, navy],
        [870, "Second Thought  -  Think before you act.", 26, orange],
    ]
    for line in lines:
        pen.text((700, line[0]), line[1], font=font(line[2]), fill=line[3], anchor="mm")

    # A line under the name
    pen.line([380, 525, 1020, 525], fill=navy, width=2)

    file = io.BytesIO()
    picture.save(file, format="PNG")
    return file.getvalue()


def certificate(streak):
    st.subheader(w("cert_title"))
    if streak < CERTIFICATE_STREAK:
        st.caption("🔒 " + w("cert_locked").replace("{n}", str(CERTIFICATE_STREAK - streak)))
        st.progress(streak / CERTIFICATE_STREAK)
        return

    name = st.text_input(w("cert_name"), max_chars=28, key="cert_name")
    st.caption(w("cert_letters"))
    name = name.strip()
    if name == "":
        return
    # No mean words on a certificate!
    if safety.is_safe_to_show(name) == False:
        st.warning(w("cert_bad_name"))
        return
    picture = make_certificate(name, streak)
    st.image(picture, use_container_width=True)
    st.download_button(w("cert_download"), picture, file_name="second_thought_certificate.png",
                       mime="image/png", use_container_width=True)


# ---------- ✋ Class pledge ----------
# The teacher starts a pledge and gets a 4-letter code. Students type the code
# (or scan the QR) and take the pledge. The counter on the teacher's screen grows.
# No names are saved, only the number. The numbers reset when the server restarts.

PLEDGE = [
    "I will think before I send.",
    "I will not join in when someone is being picked on.",
    "I will not forward rumours or scams.",
    "I will tell a trusted adult if something online feels wrong.",
]


@st.cache_resource
def pledge_board():
    # ONE dictionary shared by everyone using Second Thought on this server.
    # It looks like {"ABCD": 12, "KMPT": 30}: class code -> how many took the pledge.
    return {}


def new_class_code():
    # 4 random letters (no I or O, because they look like 1 and 0)
    letters = "ABCDEFGHJKLMNPQRSTUVWXYZ"
    code = ""
    for i in range(4):
        code = code + random.choice(letters)
    return code


def pledge_text():
    rows = ""
    for promise in PLEDGE:
        rows = rows + '<div class="pledge-row">✋ ' + html.escape(promise) + '</div>'
    st.markdown('<div class="card card-dark">' + rows + '</div>', unsafe_allow_html=True)


def take_pledge(code):
    # Runs when a student taps "I take the pledge"
    board = pledge_board()
    taken = st.session_state.get("pledges_taken", [])
    if code not in board:
        st.session_state["pledge_message"] = ["error", w("pledge_no_code")]
    elif code in taken:
        st.session_state["pledge_message"] = ["info", w("pledge_already")]
    else:
        board[code] = board[code] + 1
        taken.append(code)
        st.session_state["pledges_taken"] = taken
        # app.py shows this as balloons + a message at the top, on any tab
        st.session_state["pledge_party"] = w("pledge_done").replace("{n}", str(board[code]))
        st.session_state["pledge_invite"] = False   # close the pop-up


def join_pledge(code_from_link, where):
    # where = "popup" or "learn". The pledge can show in 2 places at once,
    # so each place needs its own key names.
    code = st.text_input(w("pledge_code"), value=code_from_link, max_chars=4, key="pledge_input_" + where)
    code = code.strip().upper()
    pledge_text()
    if st.button(w("pledge_take"), type="primary", use_container_width=True, key="pledge_take_" + where,
                 disabled=(len(code) != 4)):
        take_pledge(code)
        st.rerun()   # run the whole page again, so the pop-up closes and the balloons show
    message = st.session_state.get("pledge_message")
    if message is not None:
        if message[0] == "info":
            st.info(message[1])
        else:
            st.error(message[1])
        st.session_state["pledge_message"] = None


def pledge_party():
    # Balloons + "Pledge taken!" after a student takes the pledge
    text = st.session_state.get("pledge_party")
    if text is not None:
        st.balloons()
        st.toast(text, icon="✋")
        st.session_state["pledge_party"] = None


def start_class():
    board = pledge_board()
    code = new_class_code()
    while code in board:
        code = new_class_code()
    board[code] = 0
    st.session_state["my_class"] = code


def teacher_pledge():
    if "my_class" not in st.session_state or st.session_state["my_class"] not in pledge_board():
        st.caption(w("pledge_teacher_intro"))
        st.button(w("pledge_start"), type="primary", use_container_width=True, on_click=start_class)
        return
    code = st.session_state["my_class"]
    count = pledge_board()[code]
    st.markdown('<div class="pledge-code">' + code + '</div>', unsafe_allow_html=True)
    left, middle, right = st.columns([1, 2, 1])
    middle.image(qr_picture(QR_SITE + "&pledge=" + code), use_container_width=True)
    st.metric(w("pledge_count"), count)
    st.button(w("pledge_refresh"), use_container_width=True)   # any button reruns the page
    pledge_text()


def class_pledge():
    st.subheader(w("pledge_title"))
    st.caption(w("pledge_intro"))
    who = st.segmented_control(" ", ["join", "teacher"], default="join", key="pledge_who",
                               format_func=lambda name: w("pledge_" + name), label_visibility="collapsed")
    if who == "teacher":
        teacher_pledge()
    else:
        join_pledge(st.session_state.get("pledge_code", ""), "learn")
    st.caption(w("pledge_privacy"))


# ---------- 📖 Story mode ----------
# Each story: a title, 3 comic panels [emoji, words], and 3 choices [what you do, good/okay/bad, what happens]

STORIES = [
    {
        "title": "🤳 The selfie",
        "panels": [["🤳", "Riya posts a new selfie before school."],
                   ["💬", "Comments start coming in: \"🤡🤡\" and \"filter queen lol\"."],
                   ["😶", "Riya goes quiet in the class group chat."]],
        "choices": [
            ["Add a 😂 to the comments", "bad",
             "Joining in makes Riya feel that everyone is against her. Even a single emoji adds to the hurt."],
            ["Scroll past and say nothing", "okay",
             "Staying out of it is better than joining in, but Riya still feels alone. You could do more to help."],
            ["Post a kind comment and message Riya", "good",
             "This is what an upstander does. One kind comment changes the mood of the whole thread, and Riya knows that someone supports her."],
        ],
    },
    {
        "title": "🎮 The match",
        "panels": [["🎮", "Your team loses a close online match."],
                   ["😬", "Aarav made a mistake in the last round."],
                   ["⌨️", "A teammate types: \"aarav ur trash, uninstall\"."]],
        "choices": [
            ["Agree: \"fr he's so bad\"", "bad",
             "Now Aarav feels that the whole team is against him. Losing is hard, but blaming one person makes it much worse."],
            ["Leave the game without a word", "okay",
             "You did not join in, which is good. However, nobody stood up for Aarav."],
            ["Type: \"GG, we'll get them next time 💪\"", "good",
             "That is what a good teammate does. You calmed the situation and helped Aarav feel part of the team."],
        ],
    },
    {
        "title": "📰 The forward",
        "panels": [["📱", "A message arrives in your class group."],
                   ["⚠️", "\"URGENT!! Exams cancelled! Forward to 10 people or bad luck!!\""],
                   ["👀", "Everyone is forwarding it."]],
        "choices": [
            ["Forward it to 10 people", "bad",
             "Now 10 more people are confused. Messages that say \"forward this or you will have bad luck\" are always fake."],
            ["Ignore it", "okay",
             "It is good that you did not forward it. Telling the group that it might be fake would help even more."],
            ["Check the school website or ask a teacher first", "good",
             "Well done. Checking before sharing is how rumours are stopped."],
        ],
    },
    {
        "title": "🔑 The password",
        "panels": [["🎁", "A new \"friend\" online says they can get you free game diamonds."],
                   ["🔑", "\"Just send me your password and the OTP you get.\""],
                   ["⏳", "\"Hurry, the offer ends in 5 minutes!\""]],
        "choices": [
            ["Send the password and OTP", "bad",
             "This is how accounts are stolen. No genuine person needs your password or OTP, and \"hurry\" is a common scam trick."],
            ["Send an old password instead", "okay",
             "This is still risky, because people often reuse passwords. Never share any password."],
            ["Say no, block them and tell a parent", "good",
             "Well done. Never share passwords or OTPs, and treat \"hurry\" as a warning sign."],
        ],
    },
]


def pick_story_choice(number):
    st.session_state["story_choice"] = number
    st.session_state["story_party"] = True   # balloons are allowed ONE time for this choice


def new_story():
    st.session_state["story_choice"] = None


def story_mode():
    st.subheader(w("story_title"))
    st.caption(w("story_intro"))
    titles = []
    for story in STORIES:
        titles.append(story["title"])
    title = st.selectbox(w("story_pick"), titles, key="story_pick", on_change=new_story)
    story = STORIES[titles.index(title)]

    # The 3 comic panels
    panels = ""
    for i in range(len(story["panels"])):
        panel = story["panels"][i]
        panels = (panels + '<div class="comic-panel"><div class="comic-number">' + str(i + 1) + '</div>'
                  + '<div class="comic-emoji">' + panel[0] + '</div>'
                  + '<div class="comic-text">' + html.escape(panel[1]) + '</div></div>')
    st.markdown('<div class="comic">' + panels + '</div>', unsafe_allow_html=True)

    st.markdown("**" + w("story_question") + "**")
    choice = st.session_state.get("story_choice")
    if choice is None:
        for i in range(len(story["choices"])):
            st.button(story["choices"][i][0], key="story_" + str(i), on_click=pick_story_choice,
                      args=[i], use_container_width=True)
        return

    picked = story["choices"][choice]
    if picked[1] == "good":
        # The page runs again after every click, so I turn the party off after the first time
        if st.session_state.get("story_party") == True:
            st.balloons()
            st.session_state["story_party"] = False
        kind = "kind"
        title = "🌟 " + w("story_good")
    elif picked[1] == "okay":
        kind = "info"
        title = "🤔 " + w("story_okay")
    else:
        kind = "warn"
        title = "😟 " + w("story_bad")
    st.markdown('<div class="card card-' + kind + '"><div class="card-title">' + html.escape(title)
                + '</div><div class="card-text"><b>' + html.escape(picked[0]) + '</b><br>'
                + html.escape(picked[2]) + '</div></div>', unsafe_allow_html=True)
    st.button(w("story_again"), on_click=new_story, use_container_width=True)


# ---------- 🌍 Impact counter + 👍👎 "Was this helpful?" ----------
# ONE set of numbers shared by everyone using Second Thought (only numbers, never messages).
#
# The numbers are saved in my Google Sheet, so they don't go back to 0 when the app restarts:
#   - every time something happens, the app sends ONE word ("checked", "kinder", "yes" or "no")
#     to my "counter" Google Form, and the form adds it as a new row in my Google Sheet
#   - when the app starts, it reads the sheet (published as a CSV file) and counts the rows
# If these 3 settings are empty, the counter still works, but starts at 0 after a restart.
COUNTER_FORM_ID = "1FAIpQLSdGxdiWpSfxc5z-nif7WDaPaTlvEcwjs_sp1M5LkV3fJ-cQgQ"   # my counter form
COUNTER_ENTRY = "228443200"   # the entry number of its one question ("Event")
COUNTER_CSV = ("https://docs.google.com/spreadsheets/d/e/2PACX-1vS-d_DNm9cNpmPRigu6jio9JCFKUIP5REHgFCKRXXZiLM5ej52L1xw4sgqEmiH8LqeZMprdOcHz6O-w"
               "/pub?gid=695994692&single=true&output=csv")   # my counter sheet, published as CSV


@st.cache_resource
def impact_board():
    board = {"checked": 0, "kinder": 0, "yes": 0, "no": 0}
    # Start from the numbers saved in my Google Sheet
    if COUNTER_CSV != "":
        try:
            sheet = requests.get(COUNTER_CSV, timeout=10).text
            for row in sheet.splitlines()[1:]:   # [1:] skips the first row (the column names)
                word = row.split(",")[-1].strip().strip('"')   # the last column is the word
                if word in board:
                    board[word] = board[word] + 1
        except Exception:
            pass   # no internet: start from 0, the app still works
    return board


def save_to_sheet(name):
    # Sends one word to my counter form (which adds a row to my Google Sheet)
    if COUNTER_FORM_ID == "":
        return
    try:
        url = "https://docs.google.com/forms/d/e/" + COUNTER_FORM_ID + "/formResponse"
        requests.post(url, data={"entry." + COUNTER_ENTRY: name}, timeout=10)
    except Exception:
        pass   # if it fails, only this one row is missed


def count(name):
    impact_board()[name] = impact_board()[name] + 1
    # Save it in the background, so the app doesn't have to wait for Google
    threading.Thread(target=save_to_sheet, args=[name]).start()


def impact_strip():
    board = impact_board()
    parts = ["🌍 " + str(board["checked"]) + " " + w("impact_checked"),
             "🌱 " + str(board["kinder"]) + " " + w("impact_kinder")]
    votes = board["yes"] + board["no"]
    if votes > 0:
        percent = round(100 * board["yes"] / votes)
        parts.append("👍 " + str(percent) + "% " + w("impact_helpful"))
    st.markdown('<div class="impact">' + " · ".join(parts) + '</div>', unsafe_allow_html=True)


# ---------- 📊 Live impact chart (in the Feedback tab) ----------
# Reads my counter Google Sheet and counts the "checked" rows for each day.
# Only real numbers: nothing here is made up.

@st.cache_data(ttl=300)   # read the sheet again at most every 5 minutes
def checks_per_day():
    days = {}   # "12/17/2026": 8
    if COUNTER_CSV == "":
        return days
    try:
        sheet = requests.get(COUNTER_CSV, timeout=10).text
    except Exception:
        return days
    for row in sheet.splitlines()[1:]:   # skip the column names
        parts = row.split(",")
        word = parts[-1].strip().strip('"')
        day = parts[0].strip().strip('"').split(" ")[0]   # "12/17/2026 16:27:21" -> "12/17/2026"
        if word == "checked":
            days[day] = days.get(day, 0) + 1
    return days


def impact_chart():
    st.subheader(w("chart_title"))
    st.caption(w("chart_caption"))

    # 3 big numbers
    board = impact_board()
    left, middle, right = st.columns(3)
    left.metric(w("chart_checked"), board["checked"])
    middle.metric(w("chart_kinder"), board["kinder"])
    votes = board["yes"] + board["no"]
    if votes > 0:
        right.metric(w("chart_helpful"), str(round(100 * board["yes"] / votes)) + "%")

    # A bar for each day
    days = checks_per_day()
    if len(days) == 0:
        st.info(w("chart_empty"))
        return
    if len(days) == 1:
        # One bar alone isn't a useful chart, so it waits for the 2nd day
        st.caption(w("chart_soon"))
        return
    labels = []
    numbers = []
    for day in days:   # the sheet is already in time order
        date = datetime.datetime.strptime(day, "%m/%d/%Y")
        labels.append(date.strftime("%d %b"))   # "17 Dec"
        numbers.append(days[day])
    table = pandas.DataFrame({"Day": labels, w("chart_checked"): numbers})
    st.bar_chart(table, x="Day", y=w("chart_checked"), color="#F2A65A", sort=False, height=260)


# ---------- 🗓️ Tip of the day ----------
# One short safety tip. It changes every day (everyone sees the same tip on the same day).
TIPS = [
    ["Never share your OTP, not even with a friend or someone who says they're from the bank.",
     "अपना OTP कभी किसी को न बताएँ, दोस्त को भी नहीं, और बैंक वाला बनकर पूछने वाले को भी नहीं।"],
    ["Angry? Wait 10 minutes before you reply. The message will still be there.",
     "गुस्सा आ रहा है? जवाब देने से पहले 10 मिनट रुकें। मैसेज कहीं नहीं जाएगा।"],
    ["A safe adult never asks a child to keep secrets from their parents.",
     "एक सुरक्षित बड़ा व्यक्ति कभी बच्चे से माता-पिता से बातें छिपाने को नहीं कहता।"],
    ["Before you forward it, check it. If you're not sure it's true, don't send it.",
     "फॉरवर्ड करने से पहले जाँचें। अगर पक्का नहीं कि यह सच है, तो न भेजें।"],
    ["You can't win a lucky draw you never entered.",
     "जिस लकी ड्रॉ में आपने हिस्सा ही नहीं लिया, उसे आप जीत नहीं सकते।"],
    ["Use a different password for every app, and never share it.",
     "हर ऐप के लिए अलग पासवर्ड रखें, और उसे किसी को न बताएँ।"],
    ["Seen someone being bullied? A kind message to them can mean a lot.",
     "किसी को परेशान होते देखा? उन्हें भेजा एक प्यार भरा मैसेज बहुत मायने रख सकता है।"],
    ["Turn off your location in photos before you post them.",
     "फोटो पोस्ट करने से पहले उसमें लोकेशन बंद कर दें।"],
    ["Scammed or threatened online? Call 1930 or report at cybercrime.gov.in.",
     "ऑनलाइन ठगी या धमकी? 1930 पर कॉल करें या cybercrime.gov.in पर रिपोर्ट करें।"],
    ["Put your phone away an hour before bed. Your mind needs rest too.",
     "सोने से एक घंटा पहले फ़ोन दूर रख दें। आपके दिमाग को भी आराम चाहिए।"],
    ["A screenshot lasts forever, even if you delete the message.",
     "मैसेज डिलीट कर दें, फिर भी उसका स्क्रीनशॉट हमेशा रह सकता है।"],
    ["Feeling low? Talk to someone you trust, or call Tele-MANAS 14416 for free.",
     "मन उदास है? किसी भरोसेमंद व्यक्ति से बात करें, या Tele-MANAS 14416 पर मुफ़्त कॉल करें।"],
    ["Someone online you've never met is still a stranger, however friendly they seem.",
     "ऑनलाइन कोई जिससे आप कभी मिले नहीं, वह अजनबी ही है, चाहे कितना भी अच्छा लगे।"],
    ["If a message makes you rush, slow down. Scammers want you to panic.",
     "अगर कोई मैसेज जल्दबाज़ी करवाए, तो रुकिए। स्कैमर चाहते हैं कि आप घबरा जाएँ।"],
]


def tip_of_the_day():
    # toordinal() turns today's date into a number that goes up by 1 every day.
    # % len(TIPS) keeps it inside the list, so after the last tip it starts again.
    number = datetime.date.today().toordinal() % len(TIPS)
    tip = TIPS[number][0]
    if st.session_state.get("lang") == "hi":
        tip = TIPS[number][1]
    st.markdown('<div class="tip"><b>' + w("tip_label") + '</b> ' + html.escape(tip) + '</div>',
                unsafe_allow_html=True)


def helpful_vote(key):
    # Runs when 👍 or 👎 is tapped. Each answer only counts once.
    counted = st.session_state.get("votes_counted", [])
    vote = st.session_state.get(key)   # 1 = 👍, 0 = 👎
    if key in counted or vote is None:
        return
    if vote == 1:
        count("yes")
    else:
        count("no")
    counted.append(key)
    st.session_state["votes_counted"] = counted


def helpful_buttons(answer_number):
    key = "helpful_" + str(answer_number)   # a new key for every answer, so the thumbs start empty
    left, right = st.columns([3, 2], vertical_alignment="center")
    left.caption(w("helpful_question"))
    with right:
        st.feedback("thumbs", key=key, on_change=helpful_vote, args=[key])
    if st.session_state.get(key) is not None:
        st.caption(w("helpful_thanks"))


# ---------- 📊 Share my week (a picture, like "Wrapped") ----------

def make_week_picture(stats, streak):
    navy = (14, 20, 48)
    cream = (243, 238, 228)
    orange = (242, 166, 90)
    picture = Image.new("RGB", (1080, 1080), navy)
    pen = ImageDraw.Draw(picture)
    pen.rounded_rectangle([40, 40, 1040, 1040], radius=50, outline=orange, width=6)

    icon_file = os.path.join(os.path.dirname(__file__), "icon.png")
    if os.path.exists(icon_file):
        icon = Image.open(icon_file).convert("RGBA").resize((120, 120))
        picture.paste(icon, (480, 90), icon)
    pen.text((540, 270), "MY KINDNESS WEEK", font=font(64), fill=cream, anchor="mm")

    # 4 boxes: [number, words]
    boxes = [[stats["w_checked"], "messages checked"], [stats["w_kinder"], "kinder versions"],
             [stats["w_fake"], "rumours spotted"], [streak, "kindness streak"]]
    places = [[110, 360], [570, 360], [110, 640], [570, 640]]
    for i in range(4):
        x = places[i][0]
        y = places[i][1]
        pen.rounded_rectangle([x, y, x + 400, y + 240], radius=36, fill=(30, 40, 80))
        pen.text((x + 200, y + 100), str(boxes[i][0]), font=font(110), fill=orange, anchor="mm")
        pen.text((x + 200, y + 190), boxes[i][1], font=font(36), fill=cream, anchor="mm")

    pen.text((540, 960), "Think before you act.  -  Second Thought", font=font(34), fill=orange, anchor="mm")
    file = io.BytesIO()
    picture.save(file, format="PNG")
    return file.getvalue()


def share_week(streak):
    stats = st.session_state["stats"]
    with st.expander(w("week_share")):
        picture = make_week_picture(stats, streak)
        st.image(picture, use_container_width=True)
        st.download_button(w("week_download"), picture, file_name="my_kindness_week.png",
                           mime="image/png", use_container_width=True)


# ---------- 👨‍👩‍👧 Parent guide ----------
PARENT_GUIDE = """
**🚩 Signs your child might be facing trouble online**
- Suddenly upset, quiet or angry after using the phone
- Hides the screen, or stops using a favourite app or game
- Doesn't want to go to school or meet certain friends
- Sleeping badly, or always checking the phone at night

**💬 How to talk about it**
- Pick a calm moment (a walk or a car ride works better than a "big talk").
- Start with: *"Has anything online ever made you feel bad?"*
- Listen first. Stay calm, even if what you hear is upsetting.
- Say: *"Thank you for telling me. It's not your fault. We'll sort it out together."*

**🚫 What NOT to do**
- Don't take the phone away as a punishment. Children then stop telling you things.
- Don't message or confront the other child yourself. Talk to the school instead.
- Don't blame: *"Why did you post that?"* makes children hide problems.

**✅ What to do**
1. Save screenshots as proof.
2. Block and report the account in the app (see 🛟 Help → How to report or block).
3. Tell the class teacher or school counsellor.
4. For threats, scams or very serious cases: report at **cybercrime.gov.in** or call **1930**.
5. If your child seems very low: **Tele-MANAS 14416** (free, 24x7) or **Childline 1098**.
"""


def parent_guide():
    with st.expander(w("parent_title")):
        st.markdown(PARENT_GUIDE)


# ---------- 🔒 What happens to your message? ----------
# A step-by-step story, so parents and students know exactly where a message goes.

def privacy_story(open_it=False):
    with st.expander(w("privacy_title"), expanded=open_it):
        st.markdown(w("privacy_story"))


# ---------- 🚀 The future of Second Thought ----------
# This is only a page about my idea. Nothing here reads anybody's messages.

FUTURE_PAGE = """
**💡 This is an idea. It is not built yet.**

Today, you copy a message or share a screenshot to Second Thought.
In the future, I want Second Thought to help **inside** the apps you already use.

#### 🔗 Connect your chat apps
WhatsApp · Instagram · Snapchat · and more

1. **You choose** which app to connect. Everything starts switched off.
2. **Third-party software** (a tool made by another company) passes new messages to Second Thought.
3. **Second Thought checks them** for hurtful messages, scams, rumours and signs that someone is very sad.
4. **You get a quiet alert** with help on what to do next.

#### 🛡️ My rules for building it
- **Permission first.** You say yes, and a parent does too if you are under 18. You can switch it off any time.
- **Only tools that the chat apps allow.** No secret spying, and never asking for your password.
- **Be fair to the other person.** Their messages are private too, so Second Thought would not save them.
- **My own filter checks first, on your phone.** As few messages as possible go to the AI.

#### 🧩 The hard part
Private chats are locked, and chat apps don't let just any software read them.
So first I have to find out what each app allows. If an app says no,
Share to Second Thought and screenshots will still work.
"""


def future_page():
    # Shown in the 🚀 Future tab
    st.subheader(w("future_title"))
    st.markdown(FUTURE_PAGE)


# ---------- 🌱 Kindness buddy ----------
# [streak needed, emoji, name]
BUDDY_STAGES = [
    [0, "🌰", "Seed"],
    [1, "🌱", "Sprout"],
    [3, "🌿", "Little plant"],
    [5, "🪴", "Potted plant"],
    [10, "🌳", "Kindness tree"],
    [20, "🌸", "Blooming tree"],
]


def kindness_buddy(streak):
    # Finds the biggest stage I've reached, and the next one
    stage = BUDDY_STAGES[0]
    next_stage = None
    for i in range(len(BUDDY_STAGES)):
        if streak >= BUDDY_STAGES[i][0]:
            stage = BUDDY_STAGES[i]
            if i + 1 < len(BUDDY_STAGES):
                next_stage = BUDDY_STAGES[i + 1]
            else:
                next_stage = None

    if next_stage is None:
        left_text = w("buddy_max")
    else:
        left_text = w("buddy_next").replace("{n}", str(next_stage[0] - streak)).replace("{name}", next_stage[2])

    st.markdown('<div class="buddy">'
                + '<div class="buddy-emoji">' + stage[1] + '</div>'
                + '<div class="buddy-name">' + html.escape(stage[2]) + '</div>'
                + '<div class="buddy-text">' + html.escape(left_text) + '</div>'
                + '</div>', unsafe_allow_html=True)
    if next_stage is not None:
        st.progress((streak - stage[0]) / (next_stage[0] - stage[0]))
