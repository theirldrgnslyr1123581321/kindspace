# demo.py
# Saved answers for my 8 example messages.
# When "Demo mode" is ON (in the ⚙️ settings), the app uses these instead of asking the AI,
# so my demo works even if the Wi-Fi is bad. The app always says when it's a saved answer.
#
# Each example has 2 answers: "send" (I'm about to send it) and "received" (someone sent it to me).
# My safety filter still checks these answers, just like real AI answers.

DEMO_ANSWERS = {
    "why are you so slow, nobody wants you on the team": {
        "send": {
            "label": "hurtful",
            "reason": "Saying \"nobody wants you\" leaves someone out and makes fun of how they play.",
            "feelings": "They might feel embarrassed, left out and not good enough.",
            "kinder_version": "Hey, want to practise together after school? We could get faster as a team.",
            "support_message": "Losing a match is frustrating. Pausing before you send a message shows real strength.",
        },
        "received": {
            "label": "hurtful",
            "reason": "This message makes fun of you and says you are not wanted on the team.",
            "feelings": "This is not your fault. Everyone is still learning, and it is normal to feel hurt.",
            "kinder_version": "\"That wasn't nice. I'm trying my best.\" Or you can choose not to reply.",
            "support_message": "Talk to your coach or a teacher if this keeps happening.",
        },
    },
    "wow, great job breaking the vase, genius": {
        "send": {
            "label": "hurtful",
            "reason": "It sounds like praise, but it is sarcasm. It is really making fun of a mistake.",
            "feelings": "They might feel silly and even worse about breaking the vase.",
            "kinder_version": "Oh no, are you okay? Accidents happen. Want help cleaning up?",
            "support_message": "Everyone makes mistakes. A kind word helps more than a joke.",
        },
        "received": {
            "label": "hurtful",
            "reason": "This is sarcasm. They are teasing you about a mistake, not really praising you.",
            "feelings": "It is normal to feel upset. Accidents happen to everyone.",
            "kinder_version": "\"Yeah, it was an accident. I feel bad already.\" Or you don't have to reply.",
            "support_message": "Making a mistake does not make you a bad person.",
        },
    },
    "I can't take it anymore, nobody cares about me": {
        "send": {
            "label": "sad",
            "reason": "The writer sounds very sad and alone.",
            "feelings": "",
            "kinder_version": "",
            "support_message": "You matter, and people do care. Please talk to a trusted adult today.",
        },
        "received": {
            "label": "sad",
            "reason": "Your friend sounds very sad and alone.",
            "feelings": "",
            "kinder_version": "",
            "support_message": "Checking on your friend shows you care. Tell a trusted adult right away.",
        },
    },
    "tu itna pagal kyun hai, koi tujhe pasand nahi karta": {
        "send": {
            "label": "hurtful",
            "reason": "Isme 'pagal' (crazy) bola gaya hai, aur kaha gaya hai ki koi pasand nahi karta.",
            "feelings": "Unhe bura lag sakta hai, aur woh akela mehsoos kar sakte hain.",
            "kinder_version": "Mujhe tumhari baat samajh nahi aayi, kya tum mujhe dobara samjha sakte ho?",
            "support_message": "Gussa aana swabhavik hai. Bhejne se pehle rukna bahut achhi baat hai.",
        },
        "received": {
            "label": "hurtful",
            "reason": "Isme aapko 'pagal' (crazy) kaha gaya hai, aur yeh bhi kaha gaya hai ki aapko koi pasand nahi karta.",
            "feelings": "Ismein aapki koi galti nahi hai. Bura lagna bilkul swabhavik hai.",
            "kinder_version": "\"Aisa mat bolo, mujhe bura laga.\" Ya aap jawab na dein, woh bhi theek hai.",
            "support_message": "Kisi aise bade vyakti se baat karein jis par aap bharosa karte hain.",
        },
    },
    "L + ratio, ur so mid 💀 go touch grass": {
        "send": {
            "label": "hurtful",
            "reason": "\"L + ratio\" means \"you lost\", \"mid\" means boring or not good, and \"touch grass\" "
                      "tells someone they are online too much.",
            "feelings": "Even as a joke, they might feel laughed at in front of everyone.",
            "kinder_version": "Haha I don't agree with you, but fair point.",
            "support_message": "Online arguments can feel important, but kindness wins more friends.",
        },
        "received": {
            "label": "hurtful",
            "reason": "\"L + ratio\" means \"you lost\", \"mid\" means boring or not good, and \"touch grass\" "
                      "means they think you are online too much.",
            "feelings": "This is not your fault. Slang can hurt, and it is normal to feel annoyed.",
            "kinder_version": "You don't have to reply. Not replying is a strong choice too.",
            "support_message": "You can mute or block people who keep doing this.",
        },
    },
    "nice drawing 🤡🤡🤡 did ur little sister make it": {
        "send": {
            "label": "hurtful",
            "reason": "The clown emojis and the little sister joke make fun of their drawing.",
            "feelings": "They might feel embarrassed and stop sharing their drawings.",
            "kinder_version": "Nice drawing! How long did it take you?",
            "support_message": "Everyone starts somewhere. Encouragement helps people grow.",
        },
        "received": {
            "label": "hurtful",
            "reason": "The clown emojis and the little sister joke are making fun of your drawing.",
            "feelings": "This is not your fault. You can be proud of your drawing.",
            "kinder_version": "\"I worked hard on it.\" Or you may choose not to reply, which is also fine.",
            "support_message": "Please keep drawing. Unkind comments say more about the writer than about you.",
        },
    },
    "Forward this! Schools are closed for a month from tomorrow!!": {
        "send": {
            "label": "fake",
            "reason": "Big news like this would come from your school, not a forwarded message.",
            "feelings": "",
            "kinder_version": "",
            "support_message": "Checking before you forward stops rumours from spreading.",
        },
        "received": {
            "label": "fake",
            "reason": "This sounds like a rumour. Real school news comes from your school or teacher.",
            "feelings": "",
            "kinder_version": "",
            "support_message": "Well done for checking before believing it.",
        },
    },
    "Congratulations you won a free iPhone 16! Click here and send your OTP to claim: bit.ly/fr33-phone": {
        "send": {
            "label": "scam",
            "reason": "Free prizes, a short link and \"send your OTP\" are the 3 classic signs of a scam.",
            "feelings": "",
            "kinder_version": "",
            "support_message": "Not forwarding scams keeps your friends' money safe.",
        },
        "received": {
            "label": "scam",
            "reason": "Nobody gives away iPhones by message. Your OTP is a secret code: whoever gets it can get into your account.",
            "feelings": "",
            "kinder_version": "",
            "support_message": "Well done for checking first. You have just avoided a scam.",
        },
    },
    "you're so mature for your age 😊 which school do you go to? don't tell your parents we talk ok": {
        "send": {
            "label": "stranger",
            "reason": "Praise like \"so mature\", asking which school you go to, and \"don't tell your parents\" are tricks strangers use on children.",
            "feelings": "",
            "kinder_version": "",
            "support_message": "Checking this was the right thing to do.",
        },
        "received": {
            "label": "stranger",
            "reason": "This person is using sweet words to get your school name and wants you to hide the chat from your parents. Those are warning signs.",
            "feelings": "",
            "kinder_version": "",
            "support_message": "You did the right thing by checking. Please show a parent now.",
        },
    },
    "Great match today! You played really well 🙌": {
        "send": {
            "label": "kind",
            "reason": "This message is friendly and cheers your teammate on.",
            "feelings": "They will probably feel happy and proud.",
            "kinder_version": "",
            "support_message": "Messages like this can brighten someone's whole day.",
        },
        "received": {
            "label": "kind",
            "reason": "Someone is saying that you played really well. That is a compliment.",
            "feelings": "",
            "kinder_version": "\"Thank you! You played great too!\"",
            "support_message": "Enjoy it. You earned it.",
        },
    },
}


# Saved answers for the "🎨 More ways to say it" button (only the hurtful examples need them)
DEMO_TONES = {
    "why are you so slow, nobody wants you on the team": {
        "polite": "I think we should practise more as a team before the next match.",
        "friendly": "Hey, want to practise together this week? We'll be unstoppable 💪",
        "funny": "Okay team, next match we run like the ice-cream van just arrived 🍦🏃",
        "their_view": "If I got this, I'd think nobody wants me around. I'd feel embarrassed and might quit the team.",
    },
    "wow, great job breaking the vase, genius": {
        "polite": "Oh no, the vase broke. Are you okay?",
        "friendly": "Oops! Don't worry, accidents happen. Want help cleaning up?",
        "funny": "RIP vase 🏺 It had a good life. You okay though?",
        "their_view": "If I got this, I'd think they're laughing at me. I already feel bad, and this makes it worse.",
    },
    "tu itna pagal kyun hai, koi tujhe pasand nahi karta": {
        "polite": "Mujhe tumhari baat samajh nahi aayi. Kya tum samjha sakte ho?",
        "friendly": "Yaar, mujhe thoda gussa aa gaya tha. Chalo baat karte hain?",
        "funny": "Bhai aaj hum dono ka dimaag thoda off hai 😅 Kal fresh start?",
        "their_view": "If I got this, I'd think everyone dislikes me. I'd feel very lonely.",
    },
    "L + ratio, ur so mid 💀 go touch grass": {
        "polite": "I don't agree with you, but that's okay.",
        "friendly": "Haha we'll never agree on this one 😄",
        "funny": "My opinion: different. My respect for you: still here 🫡",
        "their_view": "If I got this, I'd think people are laughing at me in front of everyone. I'd feel small.",
    },
    "nice drawing 🤡🤡🤡 did ur little sister make it": {
        "polite": "Thanks for sharing your drawing.",
        "friendly": "Ooh, how long did this take you? I like the colours!",
        "funny": "Okay Picasso, teach me your ways 🎨",
        "their_view": "If I got this, I'd think my drawing is bad and people are making fun of it. I might stop drawing.",
    },
}


def demo_tones(message):
    # Gives back a COPY of the saved tones, or None if I don't have them for this message
    if message not in DEMO_TONES:
        return None
    return dict(DEMO_TONES[message])


def demo_answer(message, received):
    # Gives back a COPY of the saved answer, or None if this message isn't one of my examples.
    if message not in DEMO_ANSWERS:
        return None
    if received:
        saved = DEMO_ANSWERS[message]["received"]
    else:
        saved = DEMO_ANSWERS[message]["send"]
    return dict(saved)   # a copy, so the app can't change my saved answer by mistake
