# words.py
# All the words on my buttons and labels, in English AND Hindi.
# Each word is: "name": ["English", "Hindi"]
# The Marathi words are in marathi.py.
# The settings menu (⚙️) lets you pick the language.

import streamlit as st
from marathi import MARATHI

WORDS = {
    # The 5 tabs (short, so they fit in the bottom bar on phones)
    "tab_check": ["✉️ Check", "✉️ जाँचो"],
    "tab_play": ["🎮 Play", "🎮 खेलो"],
    "tab_me": ["🌱 Me", "🌱 मैं"],
    "tab_help": ["🛟 Help", "🛟 मदद"],
    "tab_learn": ["📚 Learn", "📚 सीखो"],
    "play_life": ["🧒 Life Online", "🧒 लाइफ़ ऑनलाइन"],
    "play_quiz": ["🃏 Spot the Hurt", "🃏 दुख पहचानो"],
    "play_story": ["📖 Stories", "📖 कहानियाँ"],
    "story_title": ["📖 What would you do?", "📖 तुम क्या करते?"],
    "story_intro": ["Read the story, then choose. There's no score, just see what happens.",
                    "कहानी पढ़ो, फिर चुनो। कोई नंबर नहीं, बस देखो क्या होता है।"],
    "story_pick": ["Pick a story", "कहानी चुनो"],
    "story_question": ["What do you do?", "तुम क्या करोगे?"],
    "story_good": ["Great choice!", "बहुत अच्छा फ़ैसला!"],
    "story_okay": ["Okay, but you can do more", "ठीक है, पर तुम और कर सकते हो"],
    "story_bad": ["That could hurt", "इससे दुख पहुँच सकता है"],
    "story_again": ["🔁 Try another choice", "🔁 दूसरा फ़ैसला आज़माओ"],
    "safety_title": ["🛡️ How KindSpace keeps you safe", "🛡️ KindSpace तुम्हें कैसे सुरक्षित रखता है"],

    # Welcome tour (shown the first time)
    "tour_1_title": ["👋 Welcome to KindSpace!", "👋 KindSpace में स्वागत है!"],
    "tour_1": ["Before you send a message, KindSpace helps you check how it might make someone feel.",
               "मैसेज भेजने से पहले KindSpace बताता है कि सामने वाले को कैसा लग सकता है।"],
    "tour_2_title": ["📨 Got a mean message?", "📨 किसी ने बुरा मैसेज भेजा?"],
    "tour_2": ["Check messages people send YOU too. KindSpace tells you what to do, and that it's not your fault.",
               "जो मैसेज तुम्हें आते हैं, वो भी जाँचो। KindSpace बताएगा क्या करना है, और यह तुम्हारी गलती नहीं है।"],
    "tour_3_title": ["🔒 Your messages stay private", "🔒 तुम्हारे मैसेज प्राइवेट रहते हैं"],
    "tour_3": ["An AI (from a company called Groq) reads your message. KindSpace doesn't save it, but never type passwords or your address. Tap 🆘 any time to find people who can help.",
               "Groq कंपनी का AI तुम्हारा मैसेज पढ़ता है। KindSpace उसे सेव नहीं करता, पर पासवर्ड या पता कभी मत लिखो। मदद चाहिए तो कभी भी 🆘 दबाओ।"],
    "tour_next": ["Next →", "आगे →"],
    "tour_go": ["Let's go! 🚀", "चलो शुरू करें! 🚀"],
    "tour_skip": ["Skip", "छोड़ो"],

    # Tones and "their side"
    "tones_button": ["🎨 More ways to say it + see their side", "🎨 कहने के और तरीके + उनकी तरफ़ से देखो"],
    "tones_wait": ["Writing it in different tones...", "अलग-अलग अंदाज़ में लिख रहे हैं..."],
    "tone_pick": ["Pick a tone", "अंदाज़ चुनो"],
    "tone_polite": ["😐 Polite", "😐 शिष्ट"],
    "tone_friendly": ["😊 Friendly", "😊 दोस्ताना"],
    "tone_funny": ["😂 Funny", "😂 मज़ेदार"],
    "their_view": ["👀 How THEY might read it", "👀 उन्हें यह कैसा लगेगा"],
    "copy_hint": ["📋 Tap the copy icon to copy it", "📋 कॉपी करने के लिए आइकन दबाओ"],
    "share_whatsapp": ["💬 Send on WhatsApp", "💬 WhatsApp पर भेजो"],
    "left_out": ["👥 Who is being hurt", "👥 किसे दुख पहुँच रहा है"],
    "upstander": ["🦸 Be an upstander", "🦸 मदद करने वाले बनो"],

    # Result cards
    "note_for_you": ["💛 A note for you", "💛 तुम्हारे लिए"],
    "r_hurtful_title": ["⚠️ This message is hurtful", "⚠️ यह मैसेज दुख देने वाला है"],
    "r_not_fault_title": ["💛 It's not your fault", "💛 यह तुम्हारी गलती नहीं है"],
    "r_not_fault": ["This is not your fault. It's okay to feel upset.",
                    "यह तुम्हारी गलती नहीं है। बुरा लगना ठीक है।"],
    "r_steps_title": ["🛡️ What you can do", "🛡️ तुम क्या कर सकते हो"],
    "r_steps": ["1. Don't reply when you're angry. Take a break first.\n"
                "2. Take a screenshot, so you have proof.\n"
                "3. Block or report the person in the app.\n"
                "4. Tell a parent, teacher or adult you trust.",
                "1. गुस्से में जवाब मत दो। पहले थोड़ा रुको।\n"
                "2. स्क्रीनशॉट ले लो, ताकि सबूत रहे।\n"
                "3. ऐप में उस व्यक्ति को ब्लॉक या रिपोर्ट करो।\n"
                "4. माता-पिता, टीचर या किसी भरोसेमंद बड़े को बताओ।"],
    "r_no_reply": ["You don't have to reply at all. Not replying is a strong choice too.",
                   "जवाब देना ज़रूरी नहीं है। जवाब न देना भी एक मज़बूत फ़ैसला है।"],
    "r_calm_reply": ["💬 A calm reply (or just don't reply)", "💬 एक शांत जवाब (या जवाब ही मत दो)"],
    "r_fake_title": ["🔍 This might not be true", "🔍 यह शायद सच नहीं है"],
    "r_tip": ["💡 Tip", "💡 सुझाव"],
    "r_fake_tip": ["Don't forward it. Check a trusted news website, or ask an adult.",
                   "इसे आगे मत भेजो। किसी भरोसेमंद न्यूज़ वेबसाइट पर देखो, या किसी बड़े से पूछो।"],
    "r_unsure_title": ["🤔 No mean words found", "🤔 कोई बुरे शब्द नहीं मिले"],
    "r_unsure_received": ["Offline mode can't be sure. If this message made you feel bad, talk to someone you trust.",
                          "ऑफ़लाइन मोड पक्का नहीं बता सकता। अगर इस मैसेज से बुरा लगा, तो किसी भरोसेमंद से बात करो।"],
    "r_unsure_send": ["Offline mode can't be sure. Would you be OK if someone sent this to you?",
                      "ऑफ़लाइन मोड पक्का नहीं बता सकता। अगर कोई तुम्हें यह भेजे, तो क्या तुम्हें ठीक लगेगा?"],
    "r_friendly": ["✅ This looks friendly", "✅ यह दोस्ताना लगता है"],
    "r_bullying": ["⚠️ This chat looks like bullying", "⚠️ यह चैट बुलीइंग जैसी लगती है"],
    "r_feel": ["💭 How they might feel", "💭 उन्हें कैसा लग सकता है"],
    "r_kind_reply": ["🤝 A kind reply you could send", "🤝 एक अच्छा जवाब जो तुम भेज सकते हो"],
    "r_might_hurt": ["⚠️ This might hurt someone", "⚠️ इससे किसी को दुख पहुँच सकता है"],
    "r_kinder": ["✨ Kinder version", "✨ बेहतर तरीका"],
    "r_kinder_default": ["Try saying what you really feel, like \"I felt upset when...\", without the mean words.",
                         "जो सच में महसूस हो रहा है वो कहो, जैसे \"मुझे बुरा लगा जब...\", बिना बुरे शब्दों के।"],
    "r_use_kinder": ["🌱 Use the kinder version", "🌱 बेहतर तरीका इस्तेमाल करो"],
    "r_check_share": ["🔍 Check before you share!", "🔍 शेयर करने से पहले जाँचो!"],
    "r_share_tip": ["Look for the same news on a trusted news website before you forward it.",
                    "आगे भेजने से पहले यही खबर किसी भरोसेमंद न्यूज़ वेबसाइट पर ढूँढो।"],
    "r_good_to_send": ["✅ Looks kind! Good to send.", "✅ अच्छा है! भेज सकते हो।"],
    "r_ready_title": ["🌱 Kinder message ready!", "🌱 बेहतर मैसेज तैयार है!"],
    "r_ready": ["Your kindness streak went up. This message is ready to send.",
                "तुम्हारी दयालुता स्ट्रीक बढ़ गई। यह मैसेज भेजने के लिए तैयार है।"],
    "r_new_badge": ["🏅 New badge", "🏅 नया बैज"],
    "angry_first": ["😮‍💨 Feeling angry? Breathe for 30 seconds first", "😮‍💨 गुस्सा आ रहा है? पहले 30 सेकंड साँस लो"],
    "r_scam_title": ["🎣 This looks like a scam", "🎣 यह धोखा (स्कैम) लगता है"],
    "r_scam_steps_title": ["🛡️ Stay safe", "🛡️ सुरक्षित रहो"],
    "r_scam_steps": ["1. Don't click the link.\n"
                     "2. Never share your OTP, PIN or password, not even with \"the bank\".\n"
                     "3. Don't send money or gift cards.\n"
                     "4. Show it to a parent.\n"
                     "5. Report it at cybercrime.gov.in or call 1930 (free cybercrime helpline).",
                     "1. लिंक पर क्लिक मत करो।\n"
                     "2. अपना OTP, PIN या पासवर्ड कभी मत बताओ, \"बैंक\" को भी नहीं।\n"
                     "3. पैसे या गिफ़्ट कार्ड मत भेजो।\n"
                     "4. माता-पिता को दिखाओ।\n"
                     "5. cybercrime.gov.in पर रिपोर्ट करो या 1930 पर कॉल करो (मुफ़्त साइबर क्राइम हेल्पलाइन)।"],
    "r_scam_send": ["Don't forward this. It could trick your friends into losing money or their accounts.",
                    "इसे आगे मत भेजो। इससे तुम्हारे दोस्तों के पैसे या अकाउंट जा सकते हैं।"],
    "h_read": ["You are not alone. Please talk to an adult you trust, or call 14416 for free.",
               "तुम अकेले नहीं हो। किसी भरोसेमंद बड़े से बात करो, या 14416 पर मुफ़्त कॉल करो।"],
    "read_aloud": ["Read it aloud", "पढ़कर सुनाओ"],
    "paste": ["Paste & check what I copied", "जो कॉपी किया, उसे पेस्ट करके जाँचो"],
    "paste_empty": ["Copy a message first (press and hold it, then tap Copy).",
                    "पहले कोई मैसेज कॉपी करो (उसे दबाकर रखो, फिर Copy दबाओ)।"],
    "paste_blocked": ["Your browser didn't let me read the copied text. Press and hold the message box, then tap Paste.",
                      "ब्राउज़र ने कॉपी किया हुआ पढ़ने नहीं दिया। मैसेज बॉक्स को दबाकर रखो, फिर Paste दबाओ।"],

    # Helplines card
    "h_friend_title": ["💙 Your friend might need help", "💙 तुम्हारे दोस्त को मदद चाहिए हो सकती है"],
    "h_friend": ["It sounds like your friend is going through something really hard. "
                 "You did the right thing by checking. <b>Tell a parent, teacher or another adult you trust right away</b>, "
                 "even if your friend asked you to keep it secret. You can also call for free:",
                 "लगता है तुम्हारा दोस्त किसी मुश्किल से गुज़र रहा है। तुमने जाँच कर सही किया। "
                 "<b>अभी किसी माता-पिता, टीचर या भरोसेमंद बड़े को बताओ</b>, चाहे दोस्त ने राज़ रखने को कहा हो। "
                 "तुम मुफ़्त में कॉल भी कर सकते हो:"],
    "h_you_title": ["💙 You are not alone", "💙 तुम अकेले नहीं हो"],
    "h_you": ["It sounds like things might be hard right now. "
              "<b>Please talk to a parent, teacher or another adult you trust.</b> You can also call for free:",
              "लगता है अभी चीज़ें मुश्किल हैं। <b>किसी माता-पिता, टीचर या भरोसेमंद बड़े से बात करो।</b> "
              "तुम मुफ़्त में कॉल भी कर सकते हो:"],
    "h_not_counsellor": ["KindSpace is not a counsellor. Real people can help you best.",
                         "KindSpace काउंसलर नहीं है। असली लोग तुम्हारी सबसे अच्छी मदद कर सकते हैं।"],

    # Me tab
    "report_title": ["📊 My week", "📊 मेरा हफ़्ता"],
    "report_note": ["Only on this phone. Starts again every Monday.", "सिर्फ़ इसी फ़ोन पर। हर सोमवार फिर से शुरू।"],
    "report_checked": ["messages checked", "मैसेज जाँचे"],
    "report_kinder": ["kinder versions used", "बेहतर तरीके अपनाए"],
    "report_fake": ["rumours spotted", "अफ़वाहें पकड़ीं"],
    "report_streak": ["kindness streak", "दयालुता स्ट्रीक"],
    "report_empty": ["No checks yet this week. Try checking a message!", "इस हफ़्ते अभी कोई जाँच नहीं। एक मैसेज जाँचकर देखो!"],
    "report_great": ["🎉 You chose kindness {n} time(s) this week. Amazing!", "🎉 इस हफ़्ते तुमने {n} बार दयालुता चुनी। शानदार!"],
    "report_ok": ["👍 Good start! Next time, try using a kinder version.", "👍 अच्छी शुरुआत! अगली बार बेहतर तरीका अपनाकर देखो।"],
    "challenge_title": ["🎯 Daily challenge", "🎯 आज का चैलेंज"],
    "challenge_today": ["Today's challenge", "आज का चैलेंज"],
    "challenge_button": ["✅ I did it! (+1 streak)", "✅ मैंने कर दिया! (+1 स्ट्रीक)"],
    "challenge_done": ["✅ Done for today! Come back tomorrow for a new one.", "✅ आज का हो गया! कल नया चैलेंज आएगा।"],
    "badges_title": ["🏅 My badges", "🏅 मेरे बैज"],
    "buddy_next": ["{n} more kind choice(s) to grow into a {name}!", "{n} और अच्छे फ़ैसले, फिर यह {name} बनेगा!"],
    "buddy_max": ["Your kindness buddy is fully grown. You're a kindness legend! 🌟",
                  "तुम्हारा दयालुता दोस्त पूरा बड़ा हो गया। तुम दयालुता के लेजेंड हो! 🌟"],
    "cert_title": ["🏆 My kindness certificate", "🏆 मेरा दयालुता सर्टिफ़िकेट"],
    "cert_locked": ["Make {n} more kind choice(s) to unlock your certificate.",
                    "सर्टिफ़िकेट पाने के लिए {n} और अच्छे फ़ैसले करो।"],
    "cert_name": ["Your name for the certificate", "सर्टिफ़िकेट पर तुम्हारा नाम"],
    "cert_letters": ["Use English letters, like \"Aarav Shah\".", "अंग्रेज़ी अक्षरों में लिखो, जैसे \"Aarav Shah\"।"],
    "cert_bad_name": ["Please type your real name.", "अपना असली नाम लिखो।"],
    "cert_download": ["⬇️ Download my certificate", "⬇️ मेरा सर्टिफ़िकेट डाउनलोड करो"],

    # 💬 Talk it out (talk.py)
    "talk_title": ["💬 Talk it out", "💬 बात करो"],
    "talk_intro": ["Something online bothering you? Tell KindSpace. It listens and gives ideas.",
                   "ऑनलाइन कुछ परेशान कर रहा है? KindSpace को बताओ। वो सुनेगा और आइडिया देगा।"],
    "talk_try": ["Try asking:", "ऐसे पूछो:"],
    "talk_box": ["Your message", "तुम्हारा मैसेज"],
    "talk_placeholder": ["Type what happened...", "क्या हुआ, लिखो..."],
    "talk_send": ["Send 💬", "भेजो 💬"],
    "talk_thinking": ["KindSpace is thinking...", "KindSpace सोच रहा है..."],
    "talk_clear": ["🗑️ Start a new chat", "🗑️ नई बातचीत शुरू करो"],
    "talk_privacy": ["🛡️ KindSpace doesn't save this chat. It's sent to an AI company (Groq) to answer you. Phone numbers and emails are hidden first.",
                     "🛡️ KindSpace यह बातचीत सेव नहीं करता। जवाब के लिए यह AI कंपनी (Groq) को भेजी जाती है। फ़ोन नंबर और ईमेल पहले छुपा दिए जाते हैं।"],
    "talk_offline": ["I can't reach the AI right now. Please talk to a parent, teacher or friend you trust. You can also look at the steps in this Help tab.",
                     "अभी AI से बात नहीं हो पा रही। किसी भरोसेमंद बड़े, टीचर या दोस्त से बात करो। इस Help टैब के स्टेप्स भी देखो।"],
    "talk_hidden": ["Sorry, I couldn't write a good answer to that. Could you say it another way?",
                    "माफ़ करना, मैं इसका अच्छा जवाब नहीं लिख पाया। क्या तुम इसे दूसरे तरीके से कह सकते हो?"],

    # 🌍 Impact counter + 👍👎
    "impact_checked": ["messages checked", "मैसेज चेक हुए"],
    "impact_kinder": ["made kinder", "दयालु बनाए गए"],
    "impact_helpful": ["found it helpful", "को मददगार लगा"],
    "helpful_question": ["Was this helpful?", "क्या यह मददगार था?"],
    "helpful_thanks": ["Thanks! This helps me make KindSpace better. 💛",
                       "धन्यवाद! इससे KindSpace और बेहतर बनेगा। 💛"],

    # 📊 Share my week, 👨‍👩‍👧 parent guide, 🔠 text size, 🎬 judge demo
    "week_share": ["📊 Share my kindness week", "📊 मेरा दयालुता हफ़्ता शेयर करो"],
    "week_download": ["⬇️ Download picture", "⬇️ तस्वीर डाउनलोड करो"],
    "parent_title": ["👨‍👩‍👧 Guide for parents", "👨‍👩‍👧 माता-पिता के लिए गाइड"],
    "future_title": ["🚀 The future of KindSpace", "🚀 KindSpace का भविष्य"],
    "text_size": ["Text size", "अक्षरों का आकार"],
    "text_normal": ["Normal", "सामान्य"],
    "text_big": ["Big", "बड़ा"],
    "judge_start": ["🎬 Play judge demo", "🎬 जज डेमो चलाओ"],
    "judge_next": ["⏭️ Next", "⏭️ अगला"],
    "judge_stop": ["⏹️ Stop demo", "⏹️ डेमो रोको"],

    # Play tab: quiz
    "quiz_intro": ["Is it kind or hurtful? Tap your answer.", "दयालु है या दुख देने वाला? अपना जवाब दबाओ।"],
    "quiz_kind": ["Kind", "दयालु"],
    "quiz_hurtful": ["Hurtful", "दुख देने वाला"],
    "quiz_right": ["Right!", "सही!"],
    "quiz_wrong": ["Not quite.", "नहीं।"],
    "quiz_next": ["Next →", "आगे →"],
    "quiz_again": ["🔁 Play again", "🔁 फिर से खेलो"],
    "quiz_perfect": ["Perfect! You're a Quiz Master!", "बिल्कुल सही! तुम क्विज़ मास्टर हो!"],
    "quiz_end": ["Nice try! Play again to get 10/10.", "अच्छी कोशिश! 10/10 के लिए फिर खेलो।"],

    # Help tab
    "calm_button": ["😮‍💨 Calm down (30 seconds)", "😮‍💨 शांत हो जाओ (30 सेकंड)"],
    "calm_in": ["Breathe in...", "साँस अंदर..."],
    "calm_hold": ["Hold...", "रोको..."],
    "calm_out": ["Breathe out...", "साँस बाहर..."],
    "calm_done": ["Feeling calmer? Now decide if you still want to send it. 💛",
                  "थोड़ा शांत लगा? अब सोचो कि क्या तुम अब भी इसे भेजना चाहते हो। 💛"],
    "calm_title": ["😮‍💨 Angry or upset?", "😮‍💨 गुस्सा या परेशान?"],
    "checklist_title": ["❓ Am I being cyberbullied?", "❓ क्या मेरे साथ साइबरबुलीइंग हो रही है?"],
    "checklist_intro": ["Tick what's true for you. Nobody else sees this.", "जो तुम्हारे साथ सच है, उस पर टिक करो। कोई और इसे नहीं देखता।"],
    "checklist_one_title": ["That's not okay", "यह ठीक नहीं है"],
    "checklist_one": ["What happened isn't okay. Keep a screenshot, and tell an adult you trust if it happens again.",
                      "जो हुआ वो ठीक नहीं है। स्क्रीनशॉट रखो, और अगर फिर हो तो किसी भरोसेमंद बड़े को बताओ।"],
    "checklist_many_title": ["This sounds like cyberbullying", "यह साइबरबुलीइंग लगती है"],
    "checklist_many": ["It's not your fault, and you don't have to handle it alone. "
                       "<b>Tell a parent or teacher today.</b> Save screenshots as proof, and block or report the person. "
                       "You can also call Childline at <b>1098</b> for free.",
                       "यह तुम्हारी गलती नहीं है, और तुम्हें अकेले नहीं संभालना है। "
                       "<b>आज ही माता-पिता या टीचर को बताओ।</b> सबूत के लिए स्क्रीनशॉट रखो, और उस व्यक्ति को ब्लॉक या रिपोर्ट करो। "
                       "तुम चाइल्डलाइन <b>1098</b> पर मुफ़्त कॉल भी कर सकते हो।"],
    "report_help_title": ["🚫 How to report or block", "🚫 रिपोर्ट या ब्लॉक कैसे करें"],
    "report_which_app": ["Which app?", "कौन सा ऐप?"],
    "report_tip": ["Apps sometimes move their buttons. If you can't find it, look for ⋯ or tap the person's name.",
                   "ऐप कभी-कभी बटन बदल देते हैं। न मिले तो ⋯ ढूँढो या व्यक्ति के नाम पर दबाओ।"],
    "helplines_title": ["📞 Free helplines", "📞 मुफ़्त हेल्पलाइन"],

    # Learn tab
    "slang_week": ["Slang of the week", "इस हफ़्ते का स्लैंग"],
    "slang_means": ["Means", "मतलब"],
    "slang_example": ["Example", "उदाहरण"],
    "teacher_title": ["👩‍🏫 For teachers: a 15-minute class activity", "👩‍🏫 टीचर्स के लिए: 15 मिनट की क्लास एक्टिविटी"],
    "share_title": ["📲 Share KindSpace", "📲 KindSpace शेयर करो"],
    "share_intro": ["Scan this with any phone camera to open KindSpace.", "KindSpace खोलने के लिए किसी भी फ़ोन कैमरे से इसे स्कैन करो।"],
    "pledge_title": ["✋ Class pledge", "✋ क्लास प्रतिज्ञा"],
    "pledge_intro": ["The whole class promises to be kind online, and the counter grows on the board.",
                     "पूरी क्लास ऑनलाइन दयालु रहने का वादा करती है, और बोर्ड पर गिनती बढ़ती है।"],
    "pledge_join": ["🙋 I'm a student", "🙋 मैं स्टूडेंट हूँ"],
    "pledge_teacher": ["👩‍🏫 I'm a teacher", "👩‍🏫 मैं टीचर हूँ"],
    "pledge_code": ["Class code (4 letters on the board)", "क्लास कोड (बोर्ड पर लिखे 4 अक्षर)"],
    "pledge_take": ["✋ I take the pledge", "✋ मैं प्रतिज्ञा लेता/लेती हूँ"],
    "pledge_no_code": ["I can't find that code. Check the letters on the board.",
                       "यह कोड नहीं मिला। बोर्ड पर लिखे अक्षर फिर से देखो।"],
    "pledge_already": ["You already took this pledge. Thank you! 💛", "तुम यह प्रतिज्ञा पहले ही ले चुके हो। धन्यवाद! 💛"],
    "pledge_done": ["Pledge taken! You're number {n} in your class. 🎉", "प्रतिज्ञा ले ली! तुम अपनी क्लास में नंबर {n} हो। 🎉"],
    "pledge_teacher_intro": ["Start a pledge, show this screen on the projector, and students scan the QR code.",
                             "प्रतिज्ञा शुरू करो, यह स्क्रीन प्रोजेक्टर पर दिखाओ, और स्टूडेंट्स QR कोड स्कैन करें।"],
    "pledge_start": ["🚀 Start a class pledge", "🚀 क्लास प्रतिज्ञा शुरू करो"],
    "pledge_count": ["Students who took the pledge", "प्रतिज्ञा लेने वाले स्टूडेंट्स"],
    "pledge_refresh": ["🔄 Update the count", "🔄 गिनती अपडेट करो"],
    "pledge_privacy": ["🔒 No names are saved, only the number. The count resets when KindSpace restarts.",
                       "🔒 कोई नाम सेव नहीं होता, सिर्फ़ गिनती। KindSpace दोबारा शुरू होने पर गिनती फिर से शुरू होती है।"],
    "pledge_invited": ["Your teacher invited you to take the class pledge.", "तुम्हारे टीचर ने तुम्हें क्लास प्रतिज्ञा के लिए बुलाया है।"],

    # Header
    "tagline": ["Think before you send. Grow up kind online.",
                "भेजने से पहले सोचो। ऑनलाइन दयालु बनो।"],
    "ai_on": ["AI connected", "AI जुड़ा है"],
    "ai_off": ["Offline mode", "ऑफ़लाइन मोड"],
    "badge_layers": ["🛡️ 2 safety layers", "🛡️ 2 सुरक्षा परतें"],
    "badge_lang": ["🗣️ English, Hindi & Marathi", "🗣️ English, हिंदी और मराठी"],
    "badge_shots": ["📸 Reads screenshots", "📸 स्क्रीनशॉट पढ़ता है"],
    "badge_saved": ["🔒 KindSpace doesn't save messages", "🔒 KindSpace मैसेज सेव नहीं करता"],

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
    "meter_scam": ["Scam!", "धोखा!"],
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
    "nothing_saved": ["🛡️ KindSpace doesn't save your messages. They're sent to an AI company (Groq) to be checked. Your streak and settings stay on this device.",
                      "🛡️ KindSpace तुम्हारे मैसेज सेव नहीं करता। जाँचने के लिए वे AI कंपनी (Groq) को भेजे जाते हैं। स्ट्रीक और सेटिंग्स सिर्फ़ इसी फ़ोन पर रहती हैं।"],
}


def w(name):
    # Gives back the word in the language picked in the settings.
    lang = st.session_state.get("lang")
    if lang == "hi":
        return WORDS[name][1]
    if lang == "mr" and name in MARATHI:
        return MARATHI[name]
    return WORDS[name][0]   # English (also used if a Marathi word is missing)
