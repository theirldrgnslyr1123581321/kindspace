# communities.py
# 👥 The Calm Corner: 6 interest communities on WhatsApp (morning walk, meditation, yoga...).
# Step 1: join the group on WhatsApp. Step 2: write a message, Second Thought checks it, then send it.
#
# The chatting happens IN WHATSAPP, not in Second Thought. Second Thought never stores
# or reads the group's messages. It helps in 2 ways:
#   1. Before you post: write your message here, Second Thought checks it,
#      then "Send to WhatsApp" opens WhatsApp with the message ready.
#   2. When someone else posts something: share it to Second Thought (or copy it
#      and use Paste & check in the Check tab) to understand it.
#
# A parent runs each WhatsApp group, and the invite link is only shared with people we know.

import os
import urllib.parse
import streamlit as st
import ai_helper
import safety
import ui
from words import w

# Each community: [emoji, name, Hindi name, what it is about, Hindi, an idea for a first message,
#                  invite link, picture in the group_icons folder]
# To add a link: in WhatsApp open the group, tap its name, then "Invite via link", and copy it here.
# It must start with https://chat.whatsapp.com/
COMMUNITIES = [
    ["🚶", "Morning Walk", "सुबह की सैर",
     "Plan walks together, share how many steps you walked, and enjoy some fresh air.",
     "साथ मिलकर सैर की योजना बनाएँ, अपने कदम साझा करें, और ताज़ी हवा का आनंद लें।",
     "Would anyone like to join a walk in the park on Sunday at 7 a.m.?",
     "https://chat.whatsapp.com/K5kShqWMtrlLavmfhZtJES", "morning_walk.png"],
    ["🧘", "Meditation", "ध्यान",
     "Short, calm breathing sessions to feel less stressed after a long day.",
     "लंबे दिन के बाद तनाव कम करने के लिए छोटे, शांत साँस के अभ्यास।",
     "Shall we try a five-minute breathing session together at 9 p.m. today?",
     "https://chat.whatsapp.com/F9ZsKe31df0JTgHkXkEC61", "meditation.png"],
    ["🤸", "Yoga", "योग",
     "Learn simple yoga poses and encourage each other to practise every day.",
     "आसान योगासन सीखें और रोज़ अभ्यास करने के लिए एक-दूसरे का हौसला बढ़ाएँ।",
     "Which yoga pose should we practise together this week?",
     "https://chat.whatsapp.com/K0B9x97KyhB3USCdzVGN7m", "yoga.png"],
    ["📚", "Study Buddies", "पढ़ाई के साथी",
     "Help each other with homework and revision, patiently and kindly.",
     "होमवर्क और दोहराने में धैर्य और प्यार से एक-दूसरे की मदद करें।",
     "Is anyone free to revise maths together tomorrow evening?",
     "https://chat.whatsapp.com/ECOI5JIp9lj3hrZbwNWlrP", "study_buddies.png"],
    ["🎨", "Art & Music", "कला और संगीत",
     "Share drawings, songs and things you made, and cheer each other on.",
     "अपने चित्र, गाने और बनाई हुई चीज़ें साझा करें, और एक-दूसरे का उत्साह बढ़ाएँ।",
     "I made a new drawing this week. Would anyone like to share what they made?",
     "https://chat.whatsapp.com/F1UaOsnqJyzGIZ4XpTMLJ1", "art_music.png"],
    ["🚴", "Cycling", "साइकिल चलाना",
     "Plan safe rides together, share good routes, and remind each other to wear a helmet.",
     "साथ मिलकर सुरक्षित सवारी की योजना बनाएँ, अच्छे रास्ते साझा करें, और एक-दूसरे को हेलमेट पहनने की याद दिलाएँ।",
     "Would anyone like to cycle around the lake on Saturday morning? Please bring your helmet.",
     "https://chat.whatsapp.com/J04guNxUmQSK7saKAkUrSG", "cycling.png"],
]


def check_group_message(api_key, message, prompt, offline_check):
    # Checks a message before it is posted. Same steps as the Check tab:
    # hide private info, ask the AI (or my offline filter), then my safety filter double-checks.
    clean = safety.hide_private_info(message)
    answer = None
    if api_key != "":
        with st.spinner(w("group_checking")):
            answer = ai_helper.ask_ai(api_key, clean, prompt)
    if answer is None:
        answer = offline_check(clean)
    if len(safety.find_sad_words(message)) > 0:
        answer["label"] = "sad"
    elif answer.get("label") == "kind" and len(safety.find_mean_words(message)) > 0:
        answer["label"] = "hurtful"
        answer["reason"] = "It has words that can hurt, even as a joke."
    elif answer.get("label") == "kind" and len(safety.find_scam_words(message)) >= 2:
        answer["label"] = "scam"
    elif answer.get("label") == "kind" and len(safety.find_rumour_words(message)) > 0:
        answer["label"] = "fake"
        answer["reason"] = "It asks people to forward big news, but does not say who the news is from."
    # The AI's words are checked before they are shown
    if safety.is_safe_to_show(str(answer.get("kinder_version", ""))) == False:
        answer["kinder_version"] = ""
    if safety.is_safe_explanation(str(answer.get("reason", "")), message) == False:
        answer["reason"] = ""
    # The message that will be sent: the one the student checked, with private info hidden
    answer["clean"] = clean
    return answer


def whatsapp_button(text, key):
    # Opens WhatsApp with the message ready. The student picks the group and presses send.
    link = "https://wa.me/?text=" + urllib.parse.quote(text)
    st.link_button(w("group_send"), link, type="primary", use_container_width=True, key=key)


def community_tab(api_key, prompt, offline_check, show_helplines):
    st.subheader(w("groups_title"))
    st.write(w("groups_intro"))

    # The group rules, shown first
    ui.card(w("groups_rules_title"), w("groups_rules"), "info")

    # Pick a community
    names = []
    for community in COMMUNITIES:
        names.append(community[0] + " " + community[1])
    picked = st.segmented_control(" ", names, default=names[0], key="group_pick", label_visibility="collapsed")
    if picked is None:
        picked = names[0]
    community = COMMUNITIES[names.index(picked)]

    if st.session_state.get("lang") == "hi":
        title = community[0] + " " + community[2]
        about = community[4]
    else:
        title = community[0] + " " + community[1]
        about = community[3]
    # The group's picture (the same one the WhatsApp group uses)
    picture = os.path.join(os.path.dirname(__file__), "group_icons", community[7])
    if os.path.exists(picture):
        with st.container(key="group_icon"):   # style.css makes it round, like in WhatsApp
            st.image(picture, width=110)
    ui.card(title, about, "dark")

    # STEP 1: join the group on WhatsApp (a parent made the group)
    st.markdown("#### " + w("group_step1"))
    link = community[6]
    if link.startswith("https://chat.whatsapp.com/"):
        st.link_button(w("group_join"), link, use_container_width=True, key="join_" + community[1])
        st.caption(w("group_join_note"))
    else:
        st.caption(w("group_no_link"))

    # STEP 2: write a message for the group, check it, then send it
    st.markdown("#### " + w("group_step2"))
    box_key = "group_box_" + community[1]
    message = st.text_area(w("group_write"), value=community[5], key=box_key, label_visibility="collapsed")
    if st.button(w("group_check"), key="group_check_" + community[1], use_container_width=True):
        if message.strip() == "":
            st.warning(w("type_first"))
        else:
            st.session_state["group_answer"] = [community[1], message,
                                                check_group_message(api_key, message, prompt, offline_check)]

    # Show the answer (only for this community and this exact message)
    saved = st.session_state.get("group_answer")
    if saved is not None and saved[0] == community[1] and saved[1] == message:
        answer = saved[2]
        label = answer.get("label", "unsure")
        if label == "sad":
            show_helplines()
        elif label == "kind":
            ui.card(w("group_ok_title"), w("group_ok"), "kind")
            whatsapp_button(answer["clean"], "send_" + community[1])
        elif label == "unsure":
            ui.card(w("r_unsure_title"), w("r_unsure_send"), "info")
            whatsapp_button(answer["clean"], "send_" + community[1])
        else:
            reason = answer.get("reason", "")
            if reason == "":
                reason = w("group_not_ok")
            ui.card(w("r_might_hurt"), reason, "warn")
            kinder = answer.get("kinder_version", "")
            if kinder != "":
                ui.card(w("r_kinder"), kinder, "kind")
                whatsapp_button(kinder, "send_kinder_" + community[1])
            else:
                st.caption(w("group_rewrite"))

    # When someone ELSE posts something upsetting
    ui.card(w("group_others_title"), w("group_others"), "help")
