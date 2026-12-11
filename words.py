# words.py
# All the words on my buttons and labels, in English AND Hindi.
# Each word is: "name": ["English", "Hindi"]
# The settings menu (⚙️) lets you pick the language.

import streamlit as st

WORDS = {
    # The 4 tabs (short, so they fit in the bottom bar on phones)
    "tab_check": ["✉️ Check", "✉️ जाँचो"],
    "tab_game": ["🎮 Game", "🎮 गेम"],
    "tab_slang": ["🔤 Slang", "🔤 स्लैंग"],
    "tab_safety": ["🛡️ Safety", "🛡️ सुरक्षा"],

    # Header
    "tagline": ["Think before you send. Grow up kind online.",
                "भेजने से पहले सोचो। ऑनलाइन दयालु बनो।"],
    "ai_on": ["AI connected", "AI जुड़ा है"],
    "ai_off": ["Offline mode", "ऑफ़लाइन मोड"],
    "badge_layers": ["🛡️ 2 safety layers", "🛡️ 2 सुरक्षा परतें"],
    "badge_lang": ["🗣️ Hindi & English", "🗣️ हिंदी और English"],
    "badge_shots": ["📸 Reads screenshots", "📸 स्क्रीनशॉट पढ़ता है"],
    "badge_saved": ["🔒 Nothing saved", "🔒 कुछ भी सेव नहीं होता"],

    # Check tab
    "mode_question": ["What do you want to check?", "क्या जाँचना है?"],
    "mode_send": ["✉️ I'm about to send this", "✉️ मैं यह भेजने वाला हूँ"],
    "mode_received": ["📨 Someone sent this to me", "📨 किसी ने मुझे यह भेजा"],
    "box_send": ["Message you're about to send", "जो मैसेज तुम भेजने वाले हो"],
    "box_received": ["Message someone sent you", "जो मैसेज किसी ने तुम्हें भेजा"],
    "placeholder": ["Type a message here...", "यहाँ मैसेज लिखो..."],
    "try_example": ["Or try an example:", "या एक उदाहरण आज़माओ:"],
    "speak": ["🎤 Or say it out loud", "🎤 या बोलकर बताओ"],
    "listening": ["Writing down what you said...", "तुमने जो कहा, वो लिख रहे हैं..."],
    "heard_nothing": ["I couldn't hear any words. Try again a bit closer.",
                      "कोई शब्द सुनाई नहीं दिया। थोड़ा पास से फिर कोशिश करो।"],
    "screenshot": ["📸 Or check a screenshot of a chat", "📸 या चैट का स्क्रीनशॉट जाँचो"],
    "shared_shot": ["Tap **Browse files**: the screenshot you shared will be picked for you.",
                    "**Browse files** दबाओ: तुम्हारा शेयर किया हुआ स्क्रीनशॉट अपने आप चुन लिया जाएगा।"],
    "button_send": ["✨ Check before I send", "✨ भेजने से पहले जाँचो"],
    "button_received": ["🔍 Check this message", "🔍 यह मैसेज जाँचो"],
    "type_first": ["Type a message or upload a screenshot first.",
                   "पहले मैसेज लिखो या स्क्रीनशॉट डालो।"],
    "shared_note": ["📥 Shared from another app, so I checked it for you.",
                    "📥 दूसरे ऐप से शेयर किया गया था, इसलिए मैंने जाँच दिया।"],

    # Kindness meter
    "meter_title": ["Kindness meter", "दयालुता मीटर"],
    "meter_kind": ["Kind", "दयालु"],
    "meter_unsure": ["Not sure", "पक्का नहीं"],
    "meter_fake": ["Check first", "पहले जाँचो"],
    "meter_hurtful": ["Hurtful", "दुख देने वाला"],
    "you": ["You", "तुम"],
    "them": ["Someone", "कोई"],

    # Help button
    "help_title": ["💙 Need someone to talk to?", "💙 किसी से बात करनी है?"],
    "help_text": ["You are not alone. Talk to a parent, teacher or another adult you trust. "
                  "You can also call these numbers for free, any time:",
                  "तुम अकेले नहीं हो। अपने माता-पिता, टीचर या किसी भरोसेमंद बड़े से बात करो। "
                  "तुम इन नंबरों पर कभी भी मुफ़्त में कॉल कर सकते हो:"],
    "help_tap": ["Tap a number to call it.", "कॉल करने के लिए नंबर दबाओ।"],

    # Settings menu
    "settings": ["Settings", "सेटिंग्स"],
    "language": ["Language", "भाषा"],
    "look": ["Look", "रूप"],
    "night": ["🌙 Night", "🌙 रात"],
    "day": ["☀️ Day", "☀️ दिन"],
    "demo": ["🎬 Demo mode (saved answers, works without internet)",
             "🎬 डेमो मोड (सेव जवाब, बिना इंटरनेट के)"],
    "demo_note": ["🎬 Demo mode: this is a saved answer.", "🎬 डेमो मोड: यह एक सेव किया हुआ जवाब है।"],
    "streak": ["Kindness streak", "दयालुता स्ट्रीक"],
    "my_badges": ["🏅 My badges", "🏅 मेरे बैज"],
    "reset": ["↺ Reset my streak", "↺ स्ट्रीक फिर से शुरू करो"],
    "nothing_saved": ["🛡️ Nothing you type is saved. Your streak and settings are saved only on this device.",
                      "🛡️ तुम जो लिखते हो, वो सेव नहीं होता। स्ट्रीक और सेटिंग्स सिर्फ़ इसी फ़ोन पर रहती हैं।"],
}


def w(name):
    # Gives back the word in the language picked in the settings.
    if st.session_state.get("lang") == "hi":
        return WORDS[name][1]
    return WORDS[name][0]
