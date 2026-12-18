# about.py - 💡 About (in the ☰ More tab)
# This page answers the 2 questions a businessperson asks first:
#   1. Why would normal people use Second Thought?
#   2. How can it earn money?
# My rules: Second Thought stays FREE for everyone, there are NO ads, and I NEVER sell anyone's data.

import html
import streamlit as st

from words import w


def pick(pair):
    # Each text below is [English, Hindi]. This gives back the one for the language picked in the settings.
    if st.session_state.get("lang") == "hi":
        return pair[1]
    return pair[0]


# ---------- 1. Why people use it ----------
# [emoji, who, the problem, how Second Thought helps]
WHY = [
    ["🧒", ["Children and teens", "बच्चे और किशोर"],
     ["One angry message can cost a friendship. Strangers online use sweet words to trick children.",
      "एक गुस्से वाला मैसेज दोस्ती तोड़ सकता है। ऑनलाइन अजनबी मीठी बातों से बच्चों को फँसाते हैं।"],
     ["Checks a message in seconds before it is sent, and warns them when a stranger, scam or rumour shows up.",
      "भेजने से पहले कुछ सेकंड में मैसेज जाँचता है, और अजनबी, स्कैम या अफ़वाह दिखने पर चेतावनी देता है।"]],
    ["👨‍👩‍👧", ["Parents", "माता-पिता"],
     ["They can't read every chat, and they don't understand Gen Z slang like \"unalive\" or \"mid\".",
      "वे हर चैट नहीं पढ़ सकते, और \"unalive\" या \"mid\" जैसी Gen Z भाषा नहीं समझते।"],
     ["The Slang Decoder and Parent Guide explain what their child's messages really mean, without spying.",
      "स्लैंग डिकोडर और पेरेंट गाइड बताते हैं कि बच्चे के मैसेज का असली मतलब क्या है, बिना जासूसी के।"]],
    ["👵", ["Grandparents", "दादा-दादी, नाना-नानी"],
     ["They are the easiest targets for fake bank, prize and \"your son is in trouble\" scams.",
      "नकली बैंक, इनाम और \"आपका बेटा मुसीबत में है\" वाले स्कैम का सबसे आसान निशाना वही होते हैं।"],
     ["They paste any message and get a simple answer in Hindi or English: real or scam, and what to do.",
      "वे कोई भी मैसेज डालकर हिंदी या अंग्रेज़ी में आसान जवाब पाते हैं: असली या स्कैम, और क्या करें।"]],
    ["🏫", ["Schools", "स्कूल"],
     ["Cyberbullying and online safety are now part of every school's duty, but teachers have no time or tools.",
      "साइबर बुलिंग और ऑनलाइन सुरक्षा अब हर स्कूल की ज़िम्मेदारी है, पर शिक्षकों के पास समय और साधन नहीं हैं।"],
     ["Ready-made 15-minute lessons, quizzes, a class pledge and certificates, all in one place.",
      "तैयार 15 मिनट के पाठ, क्विज़, क्लास प्रतिज्ञा और सर्टिफ़िकेट, सब एक जगह।"]],
]

# ---------- 2. How it can earn money ----------
EARN = [
    ["🤝", ["CSR sponsors", "CSR प्रायोजक"],
     ["Big companies in India must spend 2% of their profit on social good (CSR). They can sponsor Second Thought lessons, workshops and certificates in government schools.",
      "भारत में बड़ी कंपनियों को अपने मुनाफ़े का 2% समाज की भलाई (CSR) पर खर्च करना होता है। वे सरकारी स्कूलों में Second Thought के पाठ, वर्कशॉप और सर्टिफ़िकेट स्पॉन्सर कर सकती हैं।"]],
    ["🏦", ["Banks and telecom companies", "बैंक और टेलीकॉम कंपनियाँ"],
     ["They lose money and trust to scams every day. They can pay for a branded Scam or Real? quiz and scam alerts for their customers.",
      "स्कैम से उन्हें हर दिन पैसे और भरोसे का नुकसान होता है। वे अपने ग्राहकों के लिए अपने नाम वाला स्कैम या असली? क्विज़ और स्कैम चेतावनी के पैसे दे सकती हैं।"]],
    ["🎤", ["Workshops", "वर्कशॉप"],
     ["Paid online-safety workshops for schools, parents' groups and offices, using the app as the main tool.",
      "स्कूलों, अभिभावक समूहों और दफ़्तरों के लिए पैसे वाली ऑनलाइन सुरक्षा वर्कशॉप, ऐप को मुख्य साधन बनाकर।"]],
]

# ---------- 3. What I will never do ----------
NEVER = [
    ["No ads, ever. Children should not be shown ads.", "कोई विज्ञापन नहीं, कभी नहीं। बच्चों को विज्ञापन नहीं दिखाने चाहिए।"],
    ["Never sell or share anyone's data. Messages are never stored.", "किसी का डेटा कभी नहीं बेचेंगे या बाँटेंगे। मैसेज कभी सेव नहीं होते।"],
    ["Second Thought stays free for everyone. Nobody pays to be kept safe.", "Second Thought सबके लिए मुफ़्त रहेगा। सुरक्षित रहने के लिए किसी को पैसे नहीं देने होंगे।"],
]


def about_page():
    # ----- What it is -----
    st.subheader(w("about_what"))
    st.markdown('<p class="hero-about">' + w("about_text") + '</p>', unsafe_allow_html=True)

    # ----- Why people use it -----
    st.subheader(w("about_why"))
    for person in WHY:
        st.markdown('<div class="card card-dark"><div class="card-title">' + person[0] + " " + html.escape(pick(person[1]))
                    + '</div><div class="card-text"><b>' + w("about_problem") + '</b> ' + html.escape(pick(person[2]))
                    + '<br><b>' + w("about_helps") + '</b> ' + html.escape(pick(person[3])) + '</div></div>',
                    unsafe_allow_html=True)

    # ----- How it can earn money -----
    st.subheader(w("about_earn"))
    for way in EARN:
        st.markdown("**" + way[0] + " " + pick(way[1]) + "**: " + pick(way[2]))

    # ----- Promises -----
    st.subheader(w("about_never"))
    for promise in NEVER:
        st.markdown("✅ " + pick(promise))
