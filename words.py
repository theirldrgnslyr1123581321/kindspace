# words.py
# All the words on my buttons and labels, in English AND Hindi.
# Each word is: "name": ["English", "Hindi"]
# The settings menu (⚙️) lets you pick the language.
# I write politely and clearly, because parents and teachers read this too.
# (In Hindi I use "आप", the respectful way to say "you".)

import streamlit as st

WORDS = {
    # The tabs (short names, so more of them fit on a phone screen)
    "tab_check": ["✉️ Check", "✉️ जाँचें"],
    "tab_play": ["🎮 Play", "🎮 खेलें"],
    "tab_me": ["🌱 Me", "🌱 मैं"],
    "tab_help": ["🛟 Help", "🛟 मदद"],
    "tab_learn": ["📚 Learn", "📚 सीखें"],
    "tab_future": ["🚀 Future", "🚀 भविष्य"],
    "tab_feedback": ["📝 Feedback", "📝 राय"],
    "tab_more": ["☰ More", "☰ और"],
    "tab_about": ["💡 About", "💡 परिचय"],
    "play_quizzes": ["⚡ Quick quizzes", "⚡ छोटे क्विज़"],

    # 💡 About page (about.py)
    "about_what": ["💬 What is Second Thought?", "💬 Second Thought क्या है?"],
    "about_why": ["🙋 Why people use it", "🙋 लोग इसे क्यों इस्तेमाल करते हैं"],
    "about_problem": ["The problem:", "समस्या:"],
    "about_helps": ["How it helps:", "यह कैसे मदद करता है:"],
    "about_earn": ["🤝 How Second Thought can earn", "🤝 Second Thought कैसे कमा सकता है"],
    "about_never": ["🛡️ What we will never do", "🛡️ हम क्या कभी नहीं करेंगे"],
    "play_life": ["🧒 Life Online", "🧒 लाइफ़ ऑनलाइन"],
    "play_quiz": ["🃏 Spot the Hurt", "🃏 दुख पहचानें"],
    "play_story": ["📖 Stories", "📖 कहानियाँ"],
    "play_stranger": ["🎯 Safe or Stranger?", "🎯 सुरक्षित या अजनबी?"],

    # 🎯 Safe or Stranger? quiz (stranger_quiz.py). The messages stay in English.
    "sq_title": ["🎯 Safe or Stranger?", "🎯 सुरक्षित या अजनबी?"],
    "sq_intro": ["5 messages from someone online. Is each one safe, or a stranger trying to trick you?",
                 "किसी ऑनलाइन व्यक्ति के 5 मैसेज। हर मैसेज सुरक्षित है, या कोई अजनबी आपको धोखा देने की कोशिश कर रहा है?"],
    "sq_good": ["✅ Safe", "✅ सुरक्षित"],
    "sq_bad": ["🚩 Stranger", "🚩 अजनबी"],
    "sq_perfect": ["Perfect! You can spot a stranger's tricks.", "बहुत बढ़िया! आप अजनबी की चालें पहचान सकते हैं।"],
    "sq_end": ["Good try! Play again to get 5 out of 5.", "अच्छा प्रयास! 5 में से 5 के लिए फिर से खेलें।"],
    "sq_remember": ["Remember: a safe person never asks you to keep secrets from your parents. If a message feels wrong, show a trusted adult.",
                    "याद रखें: एक सुरक्षित व्यक्ति कभी आपसे माता-पिता से बातें छिपाने को नहीं कहता। अगर कोई मैसेज गलत लगे, तो किसी भरोसेमंद बड़े को दिखाएँ।"],
    "sq_again": ["🔁 Play again (new messages)", "🔁 फिर से खेलें (नए मैसेज)"],

    # 🕵️ Scam or Real? quiz (stranger_quiz.py). The messages stay in English.
    "play_scam": ["🕵️ Scam or Real?", "🕵️ स्कैम या असली?"],
    "scam_title": ["🕵️ Scam or Real?", "🕵️ स्कैम या असली?"],
    "scam_intro": ["5 messages like the ones on your phone. Is each one real, or a scam? Great for parents and grandparents too.",
                   "आपके फ़ोन जैसे 5 मैसेज। हर मैसेज असली है, या स्कैम? माता-पिता और दादा-दादी के लिए भी बढ़िया।"],
    "scam_good": ["✅ Real", "✅ असली"],
    "scam_bad": ["🚩 Scam", "🚩 स्कैम"],
    "scam_perfect": ["Perfect! Scammers can't fool you.", "बहुत बढ़िया! स्कैमर आपको धोखा नहीं दे सकते।"],
    "scam_end": ["Good try! Play again to get 5 out of 5.", "अच्छा प्रयास! 5 में से 5 के लिए फिर से खेलें।"],
    "scam_remember": ["Remember: never share an OTP, never pay to \"claim a prize\", and if you are scammed, call 1930 straight away.",
                      "याद रखें: कभी OTP न बताएँ, \"इनाम पाने\" के लिए कभी पैसे न दें, और ठगी हो जाए तो तुरंत 1930 पर कॉल करें।"],
    "scam_again": ["🔁 Play again (new messages)", "🔁 फिर से खेलें (नए मैसेज)"],

    # 🗓️ Tip of the day (features.py)
    "tip_label": ["🗓️ Tip of the day", "🗓️ आज की सलाह"],

    # 📊 Live impact chart (features.py, in the Feedback tab)
    "chart_title": ["📊 Second Thought so far", "📊 अब तक Second Thought"],
    "chart_caption": ["Real numbers: every message checked with Second Thought, day by day. Only numbers are saved, never messages.",
                      "असली आँकड़े: Second Thought से हर दिन जाँचे गए मैसेज। सिर्फ़ गिनती सेव होती है, मैसेज कभी नहीं।"],
    "chart_checked": ["Messages checked", "जाँचे गए मैसेज"],
    "chart_kinder": ["Made kinder", "नरम बनाए गए"],
    "chart_helpful": ["Found it helpful", "मददगार लगा"],
    "chart_soon": ["📈 A day-by-day chart appears here from the 2nd day.",
                   "📈 दूसरे दिन से यहाँ हर दिन का चार्ट दिखेगा।"],
    "chart_empty": ["No numbers yet. Check a message and come back!", "अभी कोई आँकड़े नहीं। एक मैसेज जाँचें और फिर आएँ!"],

    # 🖼️ Life Online results card (life.py)
    "card_title": ["🖼️ My results card", "🖼️ मेरा रिज़ल्ट कार्ड"],
    "card_download": ["⬇️ Save my results card", "⬇️ मेरा रिज़ल्ट कार्ड सेव करें"],
    "story_title": ["📖 What would you do?", "📖 आप क्या करेंगे?"],
    "story_intro": ["Read the story and then choose what to do. There is no score; you will simply see what happens next.",
                    "कहानी पढ़िए और फिर चुनिए कि आप क्या करेंगे। इसमें कोई अंक नहीं हैं; आप बस देखेंगे कि आगे क्या होता है।"],
    "story_pick": ["Choose a story", "एक कहानी चुनें"],
    "story_question": ["What would you do?", "आप क्या करेंगे?"],
    "story_good": ["A very good choice", "बहुत अच्छा निर्णय"],
    "story_okay": ["A fair choice, but you can do more", "ठीक निर्णय, पर आप और भी कर सकते हैं"],
    "story_bad": ["This choice could hurt someone", "इस निर्णय से किसी को दुख पहुँच सकता है"],
    "story_again": ["🔁 Try a different choice", "🔁 कोई दूसरा निर्णय चुनें"],
    "safety_title": ["🛡️ How Second Thought keeps you safe", "🛡️ Second Thought आपको कैसे सुरक्षित रखता है"],

    # Welcome tour (shown the first time)
    # 4 quotes, then a welcome screen. The quotes and their titles stay in English in both languages.
    "tour_1_title": ["⏳ One second can change everything", "⏳ One second can change everything"],
    "tour_1": ["Words take a second to send, and a lifetime to forget.\n\nPause. Think. Then press send.",
               "Words take a second to send, and a lifetime to forget.\n\nPause. Think. Then press send."],
    "tour_2_title": ["❤️ Real people, real feelings", "❤️ Real people, real feelings"],
    "tour_2": ["Behind every screen is a real person with real feelings.\n\nYou can't unsend a feeling.",
               "Behind every screen is a real person with real feelings.\n\nYou can't unsend a feeling."],
    "tour_3_title": ["📸 Nothing online disappears", "📸 Nothing online disappears"],
    "tour_3": ["A message can be screenshotted and shared forever, even after you delete it.",
               "A message can be screenshotted and shared forever, even after you delete it."],
    "tour_4_title": ["🛡️ Stay safe from strangers", "🛡️ Stay safe from strangers"],
    "tour_4": ["A safe adult will never ask a child to keep secrets from their parents.",
               "A safe adult will never ask a child to keep secrets from their parents."],
    "tour_5_title": ["👋 Welcome to Second Thought", "👋 Second Thought में आपका स्वागत है"],
    "tour_next": ["Next →", "आगे →"],
    "tour_go": ["Get started 🚀", "शुरू करें 🚀"],
    "tour_skip": ["Skip", "छोड़ें"],

    # 🔒 The privacy story: what happens to a message, step by step
    "privacy_title": ["🔒 What happens to your message?", "🔒 आपके मैसेज के साथ क्या होता है?"],
    "privacy_story": ["**1. You type a message** and press the Check button.\n\n"
                      "**2. Second Thought hides private details.** Before the message goes anywhere, "
                      "phone numbers and email addresses are removed from it.\n\n"
                      "**3. The message is sent to Groq.** Groq is the company that runs the AI. "
                      "Its AI reads the message and writes an answer, usually in about one second.\n\n"
                      "**4. You see the answer.** Second Thought checks the AI's answer with its own safety filter, "
                      "shows it to you, and then forgets your message. It is not stored in any database, "
                      "and nobody at Second Thought can read it later.\n\n"
                      "**5. Groq does not normally keep it.** In rare cases, Groq may keep a message for up to "
                      "30 days to check for misuse, and then it is deleted.\n\n"
                      "**6. Only your progress stays, on your own device.** Your kindness streak, badges and "
                      "settings are kept on your phone or computer. Your messages are never kept there.\n\n"
                      "*Please never type passwords, OTPs or your home address into any app, including this one.*",
                      "**1. आप मैसेज लिखते हैं** और जाँचने का बटन दबाते हैं।\n\n"
                      "**2. Second Thought निजी जानकारी छिपाता है।** मैसेज कहीं भी भेजे जाने से पहले, "
                      "उसमें से फ़ोन नंबर और ईमेल पते हटा दिए जाते हैं।\n\n"
                      "**3. मैसेज Groq को भेजा जाता है।** Groq वह कंपनी है जो AI चलाती है। "
                      "उसका AI मैसेज पढ़कर जवाब लिखता है, आमतौर पर लगभग एक सेकंड में।\n\n"
                      "**4. आपको जवाब दिखता है।** Second Thought अपने सुरक्षा फ़िल्टर से AI का जवाब जाँचता है, "
                      "आपको दिखाता है, और फिर आपका मैसेज भूल जाता है। यह किसी डेटाबेस में सेव नहीं होता, "
                      "और Second Thought में कोई भी इसे बाद में नहीं पढ़ सकता।\n\n"
                      "**5. Groq आमतौर पर इसे नहीं रखता।** कुछ विशेष मामलों में, दुरुपयोग की जाँच के लिए Groq "
                      "किसी मैसेज को अधिकतम 30 दिनों तक रख सकता है, और फिर वह मिटा दिया जाता है।\n\n"
                      "**6. केवल आपकी प्रगति आपके अपने डिवाइस पर रहती है।** आपकी दयालुता स्ट्रीक, बैज और "
                      "सेटिंग्स आपके फ़ोन या कंप्यूटर पर रहती हैं। आपके मैसेज वहाँ कभी नहीं रखे जाते।\n\n"
                      "*कृपया किसी भी ऐप में, इसमें भी, कभी पासवर्ड, OTP या घर का पता न लिखें।*"],

    # Tones and "their side"
    "tones_button": ["🎨 Other ways to say it, and how they might read it", "🎨 इसे कहने के और तरीके, और उन्हें यह कैसा लगेगा"],
    "tones_wait": ["Writing the message in different tones...", "मैसेज को अलग-अलग अंदाज़ में लिखा जा रहा है..."],
    "tone_pick": ["Choose a tone", "अंदाज़ चुनें"],
    "tone_polite": ["😐 Polite", "😐 शिष्ट"],
    "tone_friendly": ["😊 Friendly", "😊 मैत्रीपूर्ण"],
    "tone_funny": ["😂 Light-hearted", "😂 हल्का-फुल्का"],
    "their_view": ["👀 How the other person might read it", "👀 सामने वाले को यह कैसा लग सकता है"],
    "copy_hint": ["📋 Tap the copy icon to copy the message", "📋 मैसेज कॉपी करने के लिए कॉपी आइकन दबाएँ"],
    "share_whatsapp": ["💬 Send on WhatsApp", "💬 WhatsApp पर भेजें"],
    "left_out": ["👥 Who is being hurt", "👥 किसे दुख पहुँच रहा है"],
    "upstander": ["🦸 How you can help", "🦸 आप कैसे मदद कर सकते हैं"],

    # Result cards
    "note_for_you": ["💛 A note for you", "💛 आपके लिए एक संदेश"],
    "r_hurtful_title": ["⚠️ This message is hurtful", "⚠️ यह मैसेज दुख पहुँचाने वाला है"],
    "r_not_fault_title": ["💛 This is not your fault", "💛 इसमें आपकी कोई गलती नहीं है"],
    "r_not_fault": ["This is not your fault, and it is completely normal to feel upset.",
                    "इसमें आपकी कोई गलती नहीं है, और ऐसे में बुरा लगना बिल्कुल स्वाभाविक है।"],
    "r_steps_title": ["🛡️ What you can do", "🛡️ आप क्या कर सकते हैं"],
    "r_steps": ["1. Do not reply while you are angry. Take a short break first.\n"
                "2. Take a screenshot, so that you have proof.\n"
                "3. Block or report the person in the app.\n"
                "4. Tell a parent, a teacher or another adult you trust.",
                "1. गुस्से में जवाब न दें। पहले थोड़ा रुकें।\n"
                "2. स्क्रीनशॉट ले लें, ताकि आपके पास सबूत रहे।\n"
                "3. ऐप में उस व्यक्ति को ब्लॉक या रिपोर्ट करें।\n"
                "4. अपने माता-पिता, शिक्षक या किसी भरोसेमंद बड़े व्यक्ति को बताएँ।"],
    "r_no_reply": ["You do not have to reply. Choosing not to reply is also a strong decision.",
                   "जवाब देना ज़रूरी नहीं है। जवाब न देना भी एक मज़बूत निर्णय है।"],
    "r_calm_reply": ["💬 A calm reply (or you may choose not to reply)", "💬 एक शांत जवाब (या आप जवाब न देना भी चुन सकते हैं)"],
    "r_fake_title": ["🔍 This may not be true", "🔍 यह शायद सच नहीं है"],
    "r_tip": ["💡 Suggestion", "💡 सुझाव"],
    "r_fake_tip": ["Please do not forward it. Check a trusted news website first, or ask an adult.",
                   "कृपया इसे आगे न भेजें। पहले किसी भरोसेमंद समाचार वेबसाइट पर देखें, या किसी बड़े से पूछें।"],
    "r_unsure_title": ["🤔 No unkind words were found", "🤔 कोई बुरे शब्द नहीं मिले"],
    "r_unsure_received": ["The offline check cannot be completely sure. If this message made you feel bad, please talk to someone you trust.",
                          "ऑफ़लाइन जाँच पूरी तरह निश्चित नहीं हो सकती। अगर इस मैसेज से आपको बुरा लगा है, तो कृपया किसी भरोसेमंद व्यक्ति से बात करें।"],
    "r_unsure_send": ["The offline check cannot be completely sure. Ask yourself: would I be comfortable if someone sent this to me?",
                      "ऑफ़लाइन जाँच पूरी तरह निश्चित नहीं हो सकती। स्वयं से पूछें: अगर कोई मुझे यह भेजे, तो क्या मुझे ठीक लगेगा?"],
    "r_friendly": ["✅ This message looks friendly", "✅ यह मैसेज मैत्रीपूर्ण लगता है"],
    "r_bullying": ["⚠️ This conversation looks like bullying", "⚠️ यह बातचीत बुलीइंग (धमकाने) जैसी लगती है"],
    "r_feel": ["💭 How they might feel", "💭 उन्हें कैसा महसूस हो सकता है"],
    "r_kind_reply": ["🤝 A kind reply you could send", "🤝 एक अच्छा जवाब जो आप भेज सकते हैं"],
    "r_might_hurt": ["⚠️ This message might hurt someone", "⚠️ इस मैसेज से किसी को दुख पहुँच सकता है"],
    "r_kinder": ["✨ A kinder way to say it", "✨ इसे कहने का बेहतर तरीका"],
    "r_kinder_default": ["Try to say what you really feel, for example \"I felt upset when...\", without unkind words.",
                         "आप सच में जो महसूस कर रहे हैं, वह कहने की कोशिश करें, जैसे \"मुझे बुरा लगा जब...\", बिना बुरे शब्दों के।"],
    "r_use_kinder": ["🌱 Use the kinder version", "🌱 बेहतर तरीका अपनाएँ"],
    "r_check_share": ["🔍 Please check before you share", "🔍 कृपया शेयर करने से पहले जाँच लें"],
    "r_share_tip": ["Before forwarding it, look for the same news on a trusted news website.",
                    "आगे भेजने से पहले, यही खबर किसी भरोसेमंद समाचार वेबसाइट पर देखें।"],
    "r_good_to_send": ["✅ This message is kind. It is fine to send.", "✅ यह मैसेज अच्छा है। आप इसे भेज सकते हैं।"],
    "r_ready_title": ["🌱 Your kinder message is ready", "🌱 आपका बेहतर मैसेज तैयार है"],
    "r_ready": ["Your kindness streak has increased. This message is now ready to send.",
                "आपकी दयालुता स्ट्रीक बढ़ गई है। यह मैसेज अब भेजने के लिए तैयार है।"],
    "r_new_badge": ["🏅 New badge", "🏅 नया बैज"],
    "angry_first": ["😮‍💨 Feeling angry? Take 30 seconds to breathe first", "😮‍💨 गुस्सा आ रहा है? पहले 30 सेकंड साँस लें"],
    "r_scam_title": ["🎣 This looks like a scam", "🎣 यह धोखाधड़ी (स्कैम) लगती है"],
    "r_scam_steps_title": ["🛡️ How to stay safe", "🛡️ सुरक्षित कैसे रहें"],
    "r_scam_steps": ["1. Do not click the link.\n"
                     "2. Never share your OTP, PIN or password, not even with someone who says they are from \"the bank\".\n"
                     "3. Do not send money or gift cards.\n"
                     "4. Show the message to a parent.\n"
                     "5. Report it at cybercrime.gov.in or call 1930 (the free cybercrime helpline).",
                     "1. लिंक पर क्लिक न करें।\n"
                     "2. अपना OTP, PIN या पासवर्ड कभी साझा न करें, उन्हें भी नहीं जो खुद को \"बैंक\" से बताएँ।\n"
                     "3. पैसे या गिफ़्ट कार्ड न भेजें।\n"
                     "4. यह मैसेज अपने माता-पिता को दिखाएँ।\n"
                     "5. cybercrime.gov.in पर रिपोर्ट करें या 1930 पर कॉल करें (मुफ़्त साइबर क्राइम हेल्पलाइन)।"],
    "r_stranger_title": ["🚩 Be careful: this sounds like a stranger trying to trick you",
                         "🚩 सावधान: लगता है कोई अजनबी आपको बहला रहा है"],
    "r_stranger_reason": ["People who want to trick children often use very sweet words first. Asking for secrets from your parents, photos, your school, where you live or to meet are warning signs.",
                          "बच्चों को बहलाने वाले लोग अक्सर पहले बहुत मीठी बातें करते हैं। माता-पिता से राज़ रखने को कहना, फ़ोटो, आपका स्कूल, घर का पता माँगना या मिलने को कहना खतरे के संकेत हैं।"],
    "r_stranger_not_fault": ["This is NOT your fault, and you are not in trouble. A safe person never asks a child to keep secrets from their parents.",
                             "यह आपकी गलती नहीं है, और आप किसी मुसीबत में नहीं हैं। एक सुरक्षित इंसान कभी किसी बच्चे से माता-पिता से राज़ रखने को नहीं कहता।"],
    "r_stranger_steps_title": ["🛡️ What to do now", "🛡️ अब क्या करें"],
    "r_stranger_steps": ["1. Stop replying. You don't owe them an answer.\n"
                         "2. Never share your school, address, photos or when you are alone.\n"
                         "3. Never meet someone you only know online.\n"
                         "4. Show this chat to a parent or teacher RIGHT NOW. Don't delete it.\n"
                         "5. Block and report them. You can call Childline 1098 or the cybercrime helpline 1930.",
                         "1. जवाब देना बंद करें। आपको उन्हें जवाब देने की ज़रूरत नहीं है।\n"
                         "2. अपना स्कूल, पता, फ़ोटो या आप कब अकेले हैं, कभी न बताएँ।\n"
                         "3. जिसे आप सिर्फ़ ऑनलाइन जानते हैं, उससे कभी न मिलें।\n"
                         "4. यह चैट अभी माता-पिता या शिक्षक को दिखाएँ। इसे डिलीट न करें।\n"
                         "5. उन्हें ब्लॉक और रिपोर्ट करें। आप चाइल्डलाइन 1098 या साइबर क्राइम हेल्पलाइन 1930 पर कॉल कर सकते हैं।"],
    "r_scam_send": ["Please do not forward this. It could trick your friends into losing money or their accounts.",
                    "कृपया इसे आगे न भेजें। इससे आपके मित्रों के पैसे या अकाउंट खो सकते हैं।"],
    "h_read": ["You are not alone. Please talk to an adult you trust, or call 14416 for free.",
               "आप अकेले नहीं हैं। कृपया किसी भरोसेमंद बड़े व्यक्ति से बात करें, या 14416 पर मुफ़्त कॉल करें।"],
    "read_aloud": ["Read it aloud", "पढ़कर सुनाएँ"],
    "paste": ["Paste and check the copied message", "कॉपी किया गया मैसेज पेस्ट करके जाँचें"],
    "paste_empty": ["Please copy a message first (press and hold the message, then tap Copy).",
                    "कृपया पहले कोई मैसेज कॉपी करें (मैसेज को दबाकर रखें, फिर Copy दबाएँ)।"],
    "paste_blocked": ["Your browser did not allow Second Thought to read the copied text. Press and hold the message box, then tap Paste.",
                      "आपके ब्राउज़र ने Second Thought को कॉपी किया गया टेक्स्ट पढ़ने की अनुमति नहीं दी। मैसेज बॉक्स को दबाकर रखें, फिर Paste दबाएँ।"],

    # Helplines card
    "h_friend_title": ["💙 Your friend may need help", "💙 आपके मित्र को मदद की ज़रूरत हो सकती है"],
    "h_friend": ["It sounds as if your friend is going through something very difficult. "
                 "You did the right thing by checking. <b>Please tell a parent, teacher or another adult you trust straight away</b>, "
                 "even if your friend asked you to keep it a secret. You can also call these free helplines:",
                 "ऐसा लगता है कि आपका मित्र किसी बहुत कठिन समय से गुज़र रहा है। आपने जाँच करके सही किया। "
                 "<b>कृपया तुरंत अपने माता-पिता, शिक्षक या किसी भरोसेमंद बड़े व्यक्ति को बताएँ</b>, चाहे आपके मित्र ने इसे राज़ रखने को कहा हो। "
                 "आप इन मुफ़्त हेल्पलाइन पर कॉल भी कर सकते हैं:"],
    "h_you_title": ["💙 You are not alone", "💙 आप अकेले नहीं हैं"],
    "h_you": ["It sounds as if things may be very hard for you right now. "
              "<b>Please talk to a parent, teacher or another adult you trust.</b> You can also call these free helplines:",
              "ऐसा लगता है कि अभी आपके लिए समय बहुत कठिन है। <b>कृपया अपने माता-पिता, शिक्षक या किसी भरोसेमंद बड़े व्यक्ति से बात करें।</b> "
              "आप इन मुफ़्त हेल्पलाइन पर कॉल भी कर सकते हैं:"],
    "h_not_counsellor": ["Second Thought is not a counsellor. Real people are the best source of help.",
                         "Second Thought कोई काउंसलर नहीं है। सबसे अच्छी मदद असली लोग ही कर सकते हैं।"],

    # Me tab
    "report_title": ["📊 My week", "📊 मेरा सप्ताह"],
    "report_note": ["Saved only on this device. It starts again every Monday.", "केवल इसी डिवाइस पर सेव है। हर सोमवार फिर से शुरू होता है।"],
    "report_checked": ["messages checked", "मैसेज जाँचे"],
    "report_kinder": ["kinder versions used", "बेहतर तरीके अपनाए"],
    "report_fake": ["rumours spotted", "अफ़वाहें पहचानीं"],
    "report_streak": ["kindness streak", "दयालुता स्ट्रीक"],
    "report_empty": ["You have not checked any messages this week. Try checking one now.", "इस सप्ताह आपने अभी तक कोई मैसेज नहीं जाँचा है। अभी एक मैसेज जाँचकर देखें।"],
    "report_great": ["🎉 You chose kindness {n} time(s) this week. Well done.", "🎉 इस सप्ताह आपने {n} बार दयालुता चुनी। बहुत बढ़िया।"],
    "report_ok": ["👍 A good start. Next time, try using a kinder version.", "👍 अच्छी शुरुआत। अगली बार बेहतर तरीका अपनाकर देखें।"],
    "challenge_title": ["🎯 Daily challenge", "🎯 आज की चुनौती"],
    "challenge_today": ["Today's challenge", "आज की चुनौती"],
    "challenge_button": ["✅ I have done it (+1 streak)", "✅ मैंने यह कर लिया (+1 स्ट्रीक)"],
    "challenge_done": ["✅ Completed for today. A new challenge will be ready tomorrow.", "✅ आज की चुनौती पूरी हुई। कल एक नई चुनौती मिलेगी।"],
    "badges_title": ["🏅 My badges", "🏅 मेरे बैज"],
    "buddy_next": ["{n} more kind choice(s) until it grows into a {name}.", "{n} और अच्छे निर्णय, फिर यह {name} बन जाएगा।"],
    "buddy_max": ["Your kindness buddy is fully grown. Thank you for all your kind choices. 🌟",
                  "आपका दयालुता साथी पूरी तरह बड़ा हो गया है। आपके सभी अच्छे निर्णयों के लिए धन्यवाद। 🌟"],
    "cert_title": ["🏆 My kindness certificate", "🏆 मेरा दयालुता प्रमाणपत्र"],
    "cert_locked": ["Make {n} more kind choice(s) to unlock your certificate.",
                    "प्रमाणपत्र पाने के लिए {n} और अच्छे निर्णय लें।"],
    "cert_name": ["Your name for the certificate", "प्रमाणपत्र पर आपका नाम"],
    "cert_letters": ["Please use English letters, for example \"Aarav Shah\".", "कृपया अंग्रेज़ी अक्षरों में लिखें, जैसे \"Aarav Shah\"।"],
    "cert_bad_name": ["Please type your real name.", "कृपया अपना असली नाम लिखें।"],
    "cert_download": ["⬇️ Download my certificate", "⬇️ मेरा प्रमाणपत्र डाउनलोड करें"],

    # 💬 Talk it out (talk.py)
    "talk_title": ["💬 Talk it out", "💬 बात करें"],
    "talk_intro": ["Is something online troubling you? You can tell Second Thought about it. It will listen and suggest what you could do.",
                   "क्या ऑनलाइन कुछ आपको परेशान कर रहा है? आप Second Thought को बता सकते हैं। वह आपकी बात सुनेगा और सुझाव देगा कि आप क्या कर सकते हैं।"],
    "talk_try": ["You could ask:", "आप यह पूछ सकते हैं:"],
    "talk_box": ["Your message", "आपका मैसेज"],
    "talk_placeholder": ["Describe what happened...", "बताइए कि क्या हुआ..."],
    "talk_send": ["Send 💬", "भेजें 💬"],
    "talk_thinking": ["Second Thought is preparing a reply...", "Second Thought जवाब तैयार कर रहा है..."],
    "talk_clear": ["🗑️ Start a new conversation", "🗑️ नई बातचीत शुरू करें"],
    "talk_privacy": ["🛡️ To answer you, this conversation is sent to Groq, the company that runs the AI. Phone numbers and email addresses are hidden first, and Second Thought does not store the conversation.",
                     "🛡️ आपको जवाब देने के लिए यह बातचीत Groq को भेजी जाती है, जो AI चलाने वाली कंपनी है। फ़ोन नंबर और ईमेल पते पहले छिपा दिए जाते हैं, और Second Thought बातचीत सेव नहीं करता।"],
    "talk_offline": ["Second Thought cannot reach the AI at the moment. Please talk to a parent, teacher or friend you trust. You can also follow the steps further down in this Help tab.",
                     "Second Thought अभी AI से जुड़ नहीं पा रहा है। कृपया अपने माता-पिता, शिक्षक या किसी भरोसेमंद मित्र से बात करें। आप इसी Help टैब में नीचे दिए गए कदम भी देख सकते हैं।"],
    "talk_hidden": ["Sorry, Second Thought could not write a suitable answer to that. Could you please say it in a different way?",
                    "क्षमा करें, Second Thought इसका उचित जवाब नहीं लिख पाया। क्या आप कृपया इसे किसी दूसरे तरीके से कह सकते हैं?"],

    # 🌍 Impact counter + 👍👎
    "impact_checked": ["messages checked", "मैसेज जाँचे गए"],
    "impact_kinder": ["made kinder", "बेहतर बनाए गए"],
    "impact_helpful": ["found it helpful", "को उपयोगी लगा"],
    "helpful_question": ["Was this helpful?", "क्या यह उपयोगी था?"],
    "helpful_thanks": ["Thank you. Your feedback helps to improve Second Thought. 💛",
                       "धन्यवाद। आपकी राय से Second Thought को बेहतर बनाने में मदद मिलती है। 💛"],

    # 📊 Share my week, 👨‍👩‍👧 parent guide, 🔠 text size, 🎬 judge demo
    "week_share": ["📊 Share my kindness week", "📊 मेरा दयालुता सप्ताह साझा करें"],
    "week_download": ["⬇️ Download the picture", "⬇️ चित्र डाउनलोड करें"],
    "parent_title": ["👨‍👩‍👧 Guide for parents", "👨‍👩‍👧 माता-पिता के लिए मार्गदर्शिका"],
    "future_title": ["🚀 The future of Second Thought", "🚀 Second Thought का भविष्य"],
    "text_size": ["Text size", "अक्षरों का आकार"],
    "text_normal": ["Normal", "सामान्य"],
    "text_big": ["Large", "बड़ा"],
    "judge_start": ["🎬 Play the judge demo", "🎬 जज डेमो चलाएँ"],
    "judge_next": ["⏭️ Next", "⏭️ अगला"],
    "judge_stop": ["⏹️ Stop the demo", "⏹️ डेमो रोकें"],

    # Play tab: quiz
    "quiz_intro": ["Is this message kind or hurtful? Tap your answer.", "क्या यह मैसेज दयालु है या दुख पहुँचाने वाला? अपना जवाब चुनें।"],
    "quiz_kind": ["Kind", "दयालु"],
    "quiz_hurtful": ["Hurtful", "दुख पहुँचाने वाला"],
    "quiz_right": ["Correct.", "सही।"],
    "quiz_wrong": ["Not quite.", "पूरी तरह सही नहीं।"],
    "quiz_next": ["Next →", "आगे →"],
    "quiz_again": ["🔁 Play again", "🔁 फिर से खेलें"],
    "quiz_perfect": ["A perfect score. You are a Quiz Master.", "पूरे अंक। आप क्विज़ मास्टर हैं।"],
    "quiz_end": ["A good attempt. Play again to aim for 10 out of 10.", "अच्छा प्रयास। 10 में से 10 के लिए फिर से खेलें।"],

    # Help tab
    "calm_button": ["😮‍💨 Calm down (30 seconds)", "😮‍💨 शांत हो जाएँ (30 सेकंड)"],
    "calm_in": ["Breathe in...", "साँस अंदर लें..."],
    "calm_hold": ["Hold...", "रोकें..."],
    "calm_out": ["Breathe out...", "साँस बाहर छोड़ें..."],
    "calm_done": ["Do you feel calmer? Now decide whether you still want to send the message. 💛",
                  "क्या आप थोड़ा शांत महसूस कर रहे हैं? अब तय करें कि क्या आप अब भी यह मैसेज भेजना चाहते हैं। 💛"],
    "calm_title": ["😮‍💨 Feeling angry or upset?", "😮‍💨 गुस्सा या परेशान महसूस कर रहे हैं?"],
    "checklist_title": ["❓ Am I being cyberbullied?", "❓ क्या मेरे साथ साइबर बुलीइंग हो रही है?"],
    "checklist_intro": ["Tick the statements that are true for you. Nobody else can see your answers.", "जो बातें आपके लिए सच हैं, उन पर टिक करें। आपके जवाब कोई और नहीं देख सकता।"],
    "checklist_one_title": ["That is not acceptable", "यह ठीक नहीं है"],
    "checklist_one": ["What happened is not acceptable. Keep a screenshot, and tell an adult you trust if it happens again.",
                      "जो हुआ वह ठीक नहीं है। एक स्क्रीनशॉट रखें, और अगर ऐसा फिर हो तो किसी भरोसेमंद बड़े व्यक्ति को बताएँ।"],
    "checklist_many_title": ["This sounds like cyberbullying", "यह साइबर बुलीइंग लगती है"],
    "checklist_many": ["It is not your fault, and you do not have to deal with it alone. "
                       "<b>Please tell a parent or teacher today.</b> Save screenshots as proof, and block or report the person. "
                       "You can also call Childline on <b>1098</b> for free.",
                       "इसमें आपकी कोई गलती नहीं है, और आपको इसका सामना अकेले नहीं करना है। "
                       "<b>कृपया आज ही अपने माता-पिता या शिक्षक को बताएँ।</b> सबूत के लिए स्क्रीनशॉट रखें, और उस व्यक्ति को ब्लॉक या रिपोर्ट करें। "
                       "आप चाइल्डलाइन <b>1098</b> पर मुफ़्त कॉल भी कर सकते हैं।"],
    "report_help_title": ["🚫 How to report or block someone", "🚫 किसी को रिपोर्ट या ब्लॉक कैसे करें"],
    "report_which_app": ["Which app?", "कौन-सा ऐप?"],
    "report_tip": ["Apps sometimes move their buttons. If you cannot find the option, look for ⋯ or tap the person's name.",
                   "ऐप कभी-कभी अपने बटन बदल देते हैं। अगर विकल्प न मिले, तो ⋯ ढूँढें या उस व्यक्ति के नाम पर दबाएँ।"],
    "helplines_title": ["📞 Free helplines", "📞 मुफ़्त हेल्पलाइन"],

    # Learn tab
    "slang_week": ["Slang word of the week", "इस सप्ताह का स्लैंग शब्द"],
    "slang_means": ["Meaning", "अर्थ"],
    "slang_example": ["Example", "उदाहरण"],
    "teacher_title": ["👩‍🏫 For teachers: a 15-minute class activity", "👩‍🏫 शिक्षकों के लिए: 15 मिनट की कक्षा गतिविधि"],
    "share_title": ["📲 Share Second Thought", "📲 Second Thought साझा करें"],
    "share_intro": ["Scan this code with any phone camera to open Second Thought.", "Second Thought खोलने के लिए किसी भी फ़ोन कैमरे से यह कोड स्कैन करें।"],
    "pledge_title": ["✋ Class pledge", "✋ कक्षा प्रतिज्ञा"],
    "pledge_intro": ["The whole class promises to be kind online, and the count on the board increases with each pledge.",
                     "पूरी कक्षा ऑनलाइन दयालु रहने का वादा करती है, और हर प्रतिज्ञा के साथ बोर्ड पर गिनती बढ़ती है।"],
    "pledge_join": ["🙋 I am a student", "🙋 मैं विद्यार्थी हूँ"],
    "pledge_teacher": ["👩‍🏫 I am a teacher", "👩‍🏫 मैं शिक्षक हूँ"],
    "pledge_code": ["Class code (the 4 letters on the board)", "कक्षा कोड (बोर्ड पर लिखे 4 अक्षर)"],
    "pledge_take": ["✋ I take the pledge", "✋ मैं प्रतिज्ञा लेता/लेती हूँ"],
    "pledge_no_code": ["This code was not found. Please check the letters on the board.",
                       "यह कोड नहीं मिला। कृपया बोर्ड पर लिखे अक्षर दोबारा देखें।"],
    "pledge_already": ["You have already taken this pledge. Thank you. 💛", "आप यह प्रतिज्ञा पहले ही ले चुके हैं। धन्यवाद। 💛"],
    "pledge_done": ["Pledge taken. You are number {n} in your class. 🎉", "प्रतिज्ञा ले ली गई। आप अपनी कक्षा में {n}वें हैं। 🎉"],
    "pledge_teacher_intro": ["Start a pledge and show this screen on the projector. Students then scan the QR code.",
                             "प्रतिज्ञा शुरू करें और यह स्क्रीन प्रोजेक्टर पर दिखाएँ। फिर विद्यार्थी QR कोड स्कैन करें।"],
    "pledge_start": ["🚀 Start a class pledge", "🚀 कक्षा प्रतिज्ञा शुरू करें"],
    "pledge_count": ["Students who have taken the pledge", "प्रतिज्ञा लेने वाले विद्यार्थी"],
    "pledge_refresh": ["🔄 Update the count", "🔄 गिनती अपडेट करें"],
    "pledge_privacy": ["🔒 No names are saved, only the number. The count starts again when Second Thought restarts.",
                       "🔒 कोई नाम सेव नहीं होता, केवल संख्या। Second Thought दोबारा शुरू होने पर गिनती फिर से शुरू होती है।"],
    "pledge_invited": ["Your teacher has invited you to take the class pledge.", "आपके शिक्षक ने आपको कक्षा प्रतिज्ञा लेने के लिए आमंत्रित किया है।"],

    # Header
    "about_text": ["Second Thought is an AI-powered companion that encourages people to pause and reflect before they "
                   "send or respond to a message online. It identifies hurtful language, predatory approaches by "
                   "strangers, scams and misinformation, and offers kinder alternatives, clear guidance and free "
                   "helplines when someone appears to be in distress. Available in English and Hindi at no cost, it "
                   "supports everyone from children to grandparents in using the internet safely and kindly.",
                   "Second Thought एक AI-आधारित साथी है, जो लोगों को ऑनलाइन कोई मैसेज भेजने या उसका जवाब देने से "
                   "पहले रुककर सोचने के लिए प्रेरित करता है। यह दुख पहुँचाने वाली भाषा, अजनबियों की बहलाने-फुसलाने "
                   "वाली बातों, धोखाधड़ी और गलत जानकारी को पहचानता है, और बेहतर शब्द, साफ़ मार्गदर्शन और ज़रूरत "
                   "पड़ने पर मुफ़्त हेल्पलाइन देता है। English और हिंदी में मुफ़्त उपलब्ध, यह बच्चों से लेकर दादा-दादी "
                   "तक सभी को इंटरनेट का सुरक्षित और दयालु तरीके से इस्तेमाल करने में मदद करता है।"],
    "tagline": ["Think before you act.",
                "कुछ करने से पहले सोचें।"],
    "ai_on": ["AI connected", "AI जुड़ा है"],
    "ai_off": ["Offline mode", "ऑफ़लाइन मोड"],
    "badge_layers": ["🛡️ 2 safety layers", "🛡️ 2 सुरक्षा परतें"],
    "badge_lang": ["🗣️ English & Hindi", "🗣️ English और हिंदी"],
    "badge_shots": ["📸 Reads screenshots", "📸 स्क्रीनशॉट पढ़ता है"],
    "badge_saved": ["🔒 Messages are not stored", "🔒 मैसेज सेव नहीं किए जाते"],

    # Check tab
    "mode_question": ["What would you like to check?", "आप क्या जाँचना चाहते हैं?"],
    "mode_send": ["✉️ A message I am about to send", "✉️ एक मैसेज जो मैं भेजने वाला/वाली हूँ"],
    "mode_received": ["📨 A message someone sent me", "📨 एक मैसेज जो किसी ने मुझे भेजा"],
    "box_send": ["The message you are about to send", "वह मैसेज जो आप भेजने वाले हैं"],
    "box_received": ["The message someone sent you", "वह मैसेज जो किसी ने आपको भेजा"],
    "placeholder": ["Type the message here...", "मैसेज यहाँ लिखें..."],
    "try_example": ["Or try an example:", "या कोई उदाहरण आज़माएँ:"],
    "speak": ["🎤 Or say the message aloud", "🎤 या मैसेज बोलकर बताएँ"],
    "listening": ["Writing down what you said...", "आपकी कही बात लिखी जा रही है..."],
    "heard_nothing": ["No words could be heard. Please try again a little closer to the microphone.",
                      "कोई शब्द सुनाई नहीं दिया। कृपया माइक्रोफ़ोन के थोड़ा पास आकर फिर से कोशिश करें।"],
    "screenshot": ["📸 Or check a screenshot of a chat", "📸 या किसी चैट का स्क्रीनशॉट जाँचें"],
    "shared_shot": ["Tap **Browse files**. The screenshot you shared will be selected for you.",
                    "**Browse files** दबाएँ। आपका साझा किया गया स्क्रीनशॉट अपने आप चुन लिया जाएगा।"],
    "button_send": ["✨ Check before I send", "✨ भेजने से पहले जाँचें"],
    "button_received": ["🔍 Check this message", "🔍 यह मैसेज जाँचें"],
    "type_first": ["Please type a message or upload a screenshot first.",
                   "कृपया पहले मैसेज लिखें या स्क्रीनशॉट अपलोड करें।"],
    "shared_note": ["📥 This message was shared from another app, so it has been checked for you.",
                    "📥 यह मैसेज दूसरे ऐप से साझा किया गया था, इसलिए इसे आपके लिए जाँच दिया गया है।"],

    # Kindness meter
    "meter_title": ["Kindness meter", "दयालुता मीटर"],
    "meter_kind": ["Kind", "दयालु"],
    "meter_unsure": ["Not sure", "निश्चित नहीं"],
    "meter_fake": ["Check first", "पहले जाँचें"],
    "meter_hurtful": ["Hurtful", "दुख पहुँचाने वाला"],
    "meter_scam": ["Scam", "धोखाधड़ी"],
    "meter_stranger": ["Stranger alert", "अजनबी से सावधान"],
    "you": ["You", "आप"],
    "them": ["Someone", "कोई"],

    # Help button
    "help_title": ["💙 Would you like to talk to someone?", "💙 क्या आप किसी से बात करना चाहते हैं?"],
    "help_text": ["You are not alone. Please talk to a parent, teacher or another adult you trust. "
                  "You can also call these numbers for free, at any time:",
                  "आप अकेले नहीं हैं। कृपया अपने माता-पिता, शिक्षक या किसी भरोसेमंद बड़े व्यक्ति से बात करें। "
                  "आप इन नंबरों पर किसी भी समय मुफ़्त कॉल कर सकते हैं:"],
    "help_tap": ["Tap a number to call it.", "कॉल करने के लिए नंबर पर दबाएँ।"],

    # Settings menu
    "settings": ["Settings", "सेटिंग्स"],
    "language": ["Language", "भाषा"],
    "look": ["Appearance", "रूप"],
    "night": ["🌙 Night", "🌙 रात"],
    "day": ["☀️ Day", "☀️ दिन"],
    "demo": ["🎬 Demo mode (saved answers that work without the internet)",
             "🎬 डेमो मोड (सेव किए गए जवाब, जो बिना इंटरनेट के चलते हैं)"],
    "demo_note": ["🎬 Demo mode: this is a saved answer.", "🎬 डेमो मोड: यह एक सेव किया हुआ जवाब है।"],
    "streak": ["Kindness streak", "दयालुता स्ट्रीक"],
    "my_badges": ["🏅 My badges", "🏅 मेरे बैज"],
    "reset": ["↺ Reset my streak", "↺ मेरी स्ट्रीक फिर से शुरू करें"],
    "nothing_saved": ["🛡️ Second Thought does not store your messages. To check them, it sends them to Groq, the company that runs the AI. Only your streak and settings are kept, on this device.",
                      "🛡️ Second Thought आपके मैसेज सेव नहीं करता। जाँचने के लिए वह उन्हें Groq को भेजता है, जो AI चलाने वाली कंपनी है। केवल आपकी स्ट्रीक और सेटिंग्स इसी डिवाइस पर रखी जाती हैं।"],
    # 👥 The Calm Corner: our communities (communities.py)
    "tab_groups": ["👥 Calm Corner", "👥 शांत कोना"],
    "groups_title": ["👥 The Calm Corner", "👥 शांत कोना"],
    "groups_intro": ["In a fast-paced world, it is easy to react to everything with frustration. "
                     "The Calm Corner helps you connect with like-minded people and take part in activities that are good for your mind and body. "
                     "Join a WhatsApp community for something you enjoy, such as walking, meditation, yoga or cycling. "
                     "Before you post, write your message here: Second Thought checks it, and then opens WhatsApp with the message ready.",
                     "आज की तेज़ रफ़्तार दुनिया में हर बात पर झुंझलाहट आना आसान है। "
                     "शांत कोना आपको अपने जैसी सोच वाले लोगों से जोड़ता है, और ऐसी गतिविधियों का मौका देता है जो आपके मन और शरीर के लिए अच्छी हैं। "
                     "अपनी पसंद की किसी चीज़ के WhatsApp समुदाय से जुड़ें, जैसे सैर, ध्यान, योग या साइकिल चलाना। "
                     "पोस्ट करने से पहले अपना मैसेज यहाँ लिखें: Second Thought उसे जाँचेगा, और फिर WhatsApp में मैसेज तैयार करके खोलेगा।"],
    "groups_rules_title": ["📌 Community rules", "📌 समुदाय के नियम"],
    "groups_rules": ["1. Be kind and respectful to everyone.\n"
                     "2. Never share personal details, such as your address, school or photos of yourself.\n"
                     "3. Each community is run by a parent, and the link is shared only with people we know.\n"
                     "4. If anything makes you uncomfortable, leave the community and tell an adult you trust.",
                     "1. सभी के साथ दयालु और सम्मानपूर्ण रहें।\n"
                     "2. अपनी निजी जानकारी कभी साझा न करें, जैसे पता, स्कूल या अपनी तस्वीरें।\n"
                     "3. हर समुदाय एक अभिभावक चलाते हैं, और लिंक केवल जान-पहचान वालों को दिया जाता है।\n"
                     "4. अगर कुछ भी असहज लगे, तो समुदाय छोड़ दें और किसी भरोसेमंद बड़े व्यक्ति को बताएँ।"],
    "groups_pick_title": ["Communities you can join", "समुदाय जिनसे आप जुड़ सकते हैं"],
    "group_step1": ["Step 1: Join the community", "चरण 1: समुदाय से जुड़ें"],
    "group_join_note": ["This opens WhatsApp. Tap Join group. You only need to do this once.",
                        "इससे WhatsApp खुलेगा। Join group दबाएँ। यह केवल एक बार करना है।"],
    "group_step2": ["Step 2: Write your message, check it, and send it",
                    "चरण 2: अपना मैसेज लिखें, जाँचें, और भेजें"],
    "group_join": ["➕ Join this community on WhatsApp", "➕ WhatsApp पर इस समुदाय से जुड़ें"],
    "group_no_link": ["🔗 The invite link for this community will be added soon.", "🔗 इस समुदाय का आमंत्रण लिंक जल्द ही जोड़ा जाएगा।"],
    "group_write": ["Write a message for the community", "समुदाय के लिए मैसेज लिखें"],
    "group_check": ["✨ Check my message", "✨ मेरा मैसेज जाँचें"],
    "group_checking": ["Second Thought is checking your message...", "Second Thought आपका मैसेज जाँच रहा है..."],
    "group_ok_title": ["✅ Your message is ready to post", "✅ आपका मैसेज पोस्ट करने के लिए तैयार है"],
    "group_ok": ["Tap the button below. WhatsApp will open with your message ready, and you can choose the community.",
                 "नीचे दिया बटन दबाएँ। WhatsApp आपके मैसेज के साथ खुलेगा, और आप समुदाय चुन सकते हैं।"],
    "group_not_ok": ["This message could upset someone in the community.", "यह मैसेज समुदाय में किसी को परेशान कर सकता है।"],
    "group_rewrite": ["Please change your message and check it again.", "कृपया अपना मैसेज बदलें और फिर से जाँचें।"],
    "group_send": ["📤 Send to WhatsApp", "📤 WhatsApp पर भेजें"],
    "group_others_title": ["📨 Did someone else post something upsetting?", "📨 क्या किसी और ने कुछ परेशान करने वाला पोस्ट किया?"],
    "group_others": ["The community's messages stay in WhatsApp; Second Thought does not read or store them. "
                     "To check a message, press and hold it in WhatsApp and tap Share, then Second Thought "
                     "(in the Second Thought phone app). Or copy it and use Paste and check in the Check tab.",
                     "समुदाय के मैसेज WhatsApp में ही रहते हैं; Second Thought उन्हें न पढ़ता है, न सेव करता है। "
                     "किसी मैसेज को जाँचने के लिए, WhatsApp में उसे दबाकर रखें और Share दबाएँ, फिर Second Thought चुनें "
                     "(Second Thought फ़ोन ऐप में)। या उसे कॉपी करें और जाँचें टैब में पेस्ट करके जाँचें।"],

    # 📝 Feedback form (feedback.py)
    "fb_title": ["📝 Tell me what you think", "📝 मुझे अपनी राय बताएँ"],
    "fb_intro": ["Your feedback helps me make Second Thought better. It takes about 1 minute.",
                 "आपकी राय से Second Thought और बेहतर बनेगा। इसमें लगभग 1 मिनट लगता है।"],
    "fb_name": ["Your name", "आपका नाम"],
    "fb_email": ["Your email (only if you want a reply)", "आपका ईमेल (केवल अगर आप जवाब चाहते हैं)"],
    "fb_email_note": ["Your email is only used to reply to you. If you are under 13, please ask a parent first.",
                      "आपका ईमेल केवल आपको जवाब देने के लिए उपयोग होगा। अगर आपकी उम्र 13 से कम है, तो पहले माता-पिता से पूछें।"],
    "fb_rating": ["How would you rate Second Thought? ⭐", "आप Second Thought को कितने स्टार देंगे? ⭐"],
    "fb_liked": ["Which part did you like the most? ⭐", "आपको कौन-सा हिस्सा सबसे अच्छा लगा? ⭐"],
    "fb_liked_0": ["✉️ Message checker", "✉️ मैसेज जाँच"],
    "fb_liked_1": ["🚩 Stranger alert", "🚩 अजनबी चेतावनी"],
    "fb_liked_2": ["🧒 Life Online game", "🧒 लाइफ़ ऑनलाइन गेम"],
    "fb_liked_3": ["🔤 Slang Decoder", "🔤 स्लैंग डिकोडर"],
    "fb_liked_4": ["👥 The Calm Corner", "👥 शांत कोना"],
    "fb_liked_5": ["💬 Talk it out", "💬 बात करें"],
    "fb_liked_6": ["Something else", "कुछ और"],
    "fb_think": ["Did it make you think before sending a message? ⭐", "क्या इससे आपने मैसेज भेजने से पहले सोचा? ⭐"],
    "fb_think_0": ["Yes", "हाँ"],
    "fb_think_1": ["A little", "थोड़ा"],
    "fb_think_2": ["No", "नहीं"],
    "fb_tell": ["Would you recommend Second Thought to a friend or family member?", "क्या आप Second Thought के बारे में किसी दोस्त या परिवार को बताएँगे?"],
    "fb_tell_0": ["Yes", "हाँ"],
    "fb_tell_1": ["Maybe", "शायद"],
    "fb_tell_2": ["No", "नहीं"],
    "fb_box": ["Your feedback", "आपकी राय"],
    "fb_box_hint": ["What did you like? What should I change or add?",
                    "आपको क्या अच्छा लगा? मुझे क्या बदलना या जोड़ना चाहिए?"],
    "fb_send": ["Send feedback", "राय भेजें"],
    "fb_need": ["Please write your name, give a star rating, answer the 2 questions with a ⭐ and write your feedback.", "कृपया अपना नाम लिखें, स्टार दें, ⭐ वाले 2 सवालों के जवाब दें और अपनी राय लिखें।"],
    "fb_bad_email": ["That email doesn't look right. Please check it, or leave it empty.",
                     "यह ईमेल सही नहीं लग रहा। कृपया इसे जाँचें, या खाली छोड़ दें।"],
    "fb_thanks": ["Thank you! Your feedback has been sent. 💛", "धन्यवाद! आपकी राय भेज दी गई है। 💛"],
    "fb_not_saved": ["Thank you! Saving feedback is not switched on yet, so this answer was not saved.",
                     "धन्यवाद! राय सेव करना अभी चालू नहीं है, इसलिए यह जवाब सेव नहीं हुआ।"],
}


def w(name):
    # Gives back the word in the language picked in the settings.
    lang = st.session_state.get("lang")
    if lang == "hi":
        return WORDS[name][1]
    return WORDS[name][0]   # English
