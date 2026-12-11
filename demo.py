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
            "support_message": "Losing a match is frustrating. Pausing before you send shows real strength.",
        },
        "received": {
            "label": "hurtful",
            "reason": "This message makes fun of you and says you are not wanted on the team.",
            "feelings": "This is not your fault. Everyone is still learning, and it's okay to feel hurt.",
            "kinder_version": "\"That wasn't nice. I'm trying my best.\" Or you can choose not to reply.",
            "support_message": "Talk to your coach or a teacher if this keeps happening.",
        },
    },
    "wow, great job breaking the vase, genius": {
        "send": {
            "label": "hurtful",
            "reason": "It sounds like praise, but it's sarcasm: it's really making fun of a mistake.",
            "feelings": "They might feel silly and even worse about breaking the vase.",
            "kinder_version": "Oh no, are you okay? Accidents happen. Want help cleaning up?",
            "support_message": "Everyone makes mistakes. A kind word helps more than a joke.",
        },
        "received": {
            "label": "hurtful",
            "reason": "This is sarcasm. They are teasing you about a mistake, not really praising you.",
            "feelings": "It's okay to feel upset. Accidents happen to everyone.",
            "kinder_version": "\"Yeah, it was an accident. I feel bad already.\" Or you don't have to reply.",
            "support_message": "Mistakes don't make you a bad person.",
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
            "support_message": "Gussa aana normal hai. Bhejne se pehle rukna bahut achhi baat hai.",
        },
        "received": {
            "label": "hurtful",
            "reason": "Isme tumhe 'pagal' (crazy) bola gaya hai, aur kaha gaya hai ki koi pasand nahi karta.",
            "feelings": "Yeh tumhari galti nahi hai. Bura lagna bilkul theek hai.",
            "kinder_version": "\"Aisa mat bolo, mujhe bura laga.\" Ya tum reply na karo, woh bhi theek hai.",
            "support_message": "Kisi bade se baat karo jis par tum bharosa karte ho.",
        },
    },
    "L + ratio, ur so mid 💀 go touch grass": {
        "send": {
            "label": "hurtful",
            "reason": "\"L + ratio\" means \"you lost\", \"mid\" means boring or not good, and \"touch grass\" "
                      "tells someone they are online too much.",
            "feelings": "Even as a joke, they might feel laughed at in front of everyone.",
            "kinder_version": "Haha I don't agree with you, but fair point.",
            "support_message": "Online arguments feel big, but kindness wins more friends.",
        },
        "received": {
            "label": "hurtful",
            "reason": "\"L + ratio\" means \"you lost\", \"mid\" means boring or not good, and \"touch grass\" "
                      "means they think you are online too much.",
            "feelings": "It's not your fault. Slang can sting, and it's okay to feel annoyed.",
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
            "feelings": "This is not your fault. Your drawing is yours to be proud of.",
            "kinder_version": "\"I worked hard on it.\" Or just don't reply. That's okay too.",
            "support_message": "Keep drawing! Mean comments say more about them than about you.",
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
            "support_message": "Good job checking before believing it!",
        },
    },
    "Great match today! You played really well 🙌": {
        "send": {
            "label": "kind",
            "reason": "This message is friendly and cheers your teammate on.",
            "feelings": "They will probably feel happy and proud.",
            "kinder_version": "",
            "support_message": "Messages like this make someone's whole day!",
        },
        "received": {
            "label": "kind",
            "reason": "Someone is saying you played really well. That's a compliment!",
            "feelings": "",
            "kinder_version": "\"Thank you! You played great too!\"",
            "support_message": "Enjoy it, you earned it!",
        },
    },
}


def demo_answer(message, received):
    # Gives back a COPY of the saved answer, or None if this message isn't one of my examples.
    if message not in DEMO_ANSWERS:
        return None
    if received:
        saved = DEMO_ANSWERS[message]["received"]
    else:
        saved = DEMO_ANSWERS[message]["send"]
    return dict(saved)   # a copy, so the app can't change my saved answer by mistake
