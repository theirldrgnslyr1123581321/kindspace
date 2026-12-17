# safety.py
# This file is my SAFETY FILTER.
# It's my own code, so it works even when the AI doesn't.
#
# It has 6 jobs:
#   1. find_sad_words()      - finds messages where someone sounds very sad
#   2. find_mean_words()     - finds mean / hurtful words (also Gen Z slang and emojis)
#   3. find_scam_words()     - finds scam messages (fake prizes, "send your OTP")
#   4. find_rumour_words()   - finds rumours ("Forward this! Schools are closed!")
#   5. hide_private_info()   - hides emails and phone numbers
#   6. is_safe_to_show()     - checks what the AI says before showing it


# ---------- My word lists ----------

# If a message has one of these, the person might be very sad or in danger.
SAD_WORDS = [
    "want to die",
    "kill myself",
    "end my life",
    "hurt myself",
    "cut myself",
    "no reason to live",
    "cant take it anymore",
    "nobody cares about me",
    "no one cares about me",
    "i hate myself",
    "everyone hates me",
    "marna chahta",
    "marna chahti",
    "jeena nahi chahta",
    "jeena nahi chahti",
    "koi pyaar nahi karta",
    "kms",                     # Gen Z short form of "kill myself"
    "unalive myself",          # Gen Z way of saying it
    "want to unalive",
    "dont want to exist",
    "मरना चाहता",
    "मरना चाहती",
    "जीना नहीं चाहता",
    "जीना नहीं चाहती",
]

# Mean words and mean sentences.
MEAN_WORDS = [
    "stupid", "idiot", "loser", "ugly", "dumb", "fat", "freak", "weirdo",
    "moron", "fool", "pathetic", "useless", "worthless", "disgusting",
    "lame", "noob", "trash", "garbage", "clown", "jerk", "creep",
    "fatso", "smelly", "stinky", "brainless", "coward", "crybaby",
    "pagal", "bewakoof", "gadha", "ullu", "kamina", "nalayak",
    "mota", "moti", "bekaar", "nikamma",
    "पागल", "बेवकूफ", "गधा", "गधे", "उल्लू", "मोटा", "मोटी", "नालायक", "बेकार",
    "shut up", "chup kar", "hate you", "you suck", "go away", "get lost",
    "go die", "kill yourself", "kys", "nobody likes you", "no one likes you",
    "nobody wants you", "no one wants you", "cant play with us",
    "you have no friends", "i will hit you", "i will beat you",
    "nobody cares about you", "no one cares about you",
]

# Gen Z / internet slang that is used to hurt people.
# Some words are only mean when aimed at a person ("you are mid"),
# because "mid" alone could mean "midterm", so I write them as sentences.
GENZ_WORDS = [
    "l ratio", "ratio l", "ratioed", "take the l", "take this l", "big l",
    "touch grass", "skill issue", "who asked", "nobody asked", "no one asked",
    "didnt ask", "cry about it", "cope harder", "cope and seethe", "ok boomer",
    "fatherless", "motherless", "bozo", "chapri", "chhapri", "nibba", "nibbi",
    "unalive yourself", "go unalive", "get a life", "stop yapping",
    "literally nobody cares", "nobody cares bro", "you fell off",
    "pick me girl", "pick me boy", "such a pick me",
    "no rizz", "zero rizz", "negative aura", "minus aura", "lost all your aura",
    "you give me the ick", "loser energy", "npc",
    "you are mid", "so mid", "mid af",
    "you are cringe", "so cringe", "cringe af",
    "you are cooked", "bro is cooked", "she is cooked", "he is cooked",
    "you are delulu", "so delulu", "you are irrelevant", "you flopped",
    "ugly af", "dumb af", "weird af",
]

# Emojis that are often used to make fun of someone, and what they mean.
# (The AI might explain "🤡" as "clown", so I need to know they are the same.)
MEAN_EMOJIS = {"🤡": "clown", "🗑": "trash", "🤓☝": "nerd", "🖕": "rude",
               "🤮": "disgusting", "🐷": "pig", "🐖": "pig", "🐄": "cow"}

# Words that MEAN THE SAME in Hinglish, Hindi script and English.
# If the student's message has one word of a group, the AI may use the other words
# of that group to EXPLAIN it. Example: "pagal" can be explained as "पागल" or "crazy".
# (Without this, a translation looks like a NEW mean word and gets hidden.)
SAME_MEANING = [
    ["pagal", "पागल", "crazy", "mad"],
    ["bewakoof", "बेवकूफ", "मूर्ख", "fool", "stupid", "idiot"],
    ["gadha", "गधा", "गधे", "donkey", "fool", "stupid"],
    ["ullu", "उल्लू", "fool"],
    ["mota", "moti", "मोटा", "मोटी", "fat"],
    ["nalayak", "नालायक", "useless", "worthless"],
    ["bekaar", "बेकार", "useless"],
    ["nikamma", "useless", "worthless"],
    ["kamina", "jerk"],
    ["chup kar", "shut up"],
    ["koi pasand nahi karta", "koi tujhe pasand nahi karta", "tujhe koi pasand nahi karta",
     "कोई पसंद नहीं करता", "nobody likes you", "no one likes you"],
]

# Short forms people type. I change them to the full words before searching,
# so "ur so dumb" and "you are so dumb" are found the same way.
SHORT_FORMS = {"ur": "you are", "u": "you", "r": "are", "youre": "you are",
               "ya": "you", "abt": "about", "bc": "because"}

# Sentences like "you are so slow" or "why are you so weird" are also mean.
MEAN_STARTS = ["you are so", "why are you so", "you are such a", "you are a"]
MEAN_ENDINGS = ["stupid", "slow", "ugly", "weird", "annoying", "boring",
                "bad", "useless", "fat", "dumb", "loser", "clown", "cringe"]

# Words that scam and phishing messages use (fake prizes, "send your OTP", "account blocked").
# In India these are a big problem, and kids get them on WhatsApp and Instagram too.
SCAM_WORDS = [
    "otp", "share your otp", "send your otp", "send otp", "pin number", "cvv",
    "you won", "you have won", "youve won", "congratulations you", "claim your prize",
    "claim now", "free iphone", "free recharge", "free diamonds", "free uc",
    "lucky winner", "lottery", "kbc lottery", "cash prize",
    "account blocked", "account will be blocked", "kyc", "update your kyc",
    "click this link", "click the link", "click here", "bit ly", "tinyurl",
    "send money", "pay now", "gift card", "verify your account", "login here",
    "aapka account band", "inaam jeeta",
]

# Rumours and chain messages usually do 2 things:
#   1. they ask you to FORWARD them, and
#   2. they have BIG NEWS.
# I need BOTH, so "Can you forward this to mom?" is not called a rumour.
FORWARD_WORDS = [
    "forward this", "forward it to", "forward to all", "forward to everyone", "pls forward",
    "please forward", "share this with", "share with everyone", "share it with everyone",
    "send this to", "send to all", "tell everyone", "pass this on", "forwarded as received",
    "forward karo", "forward kar do", "sabko bhejo", "sabko forward", "aage bhejo",
    "फॉरवर्ड करो", "आगे भेजो", "सबको भेजो",
]
NEWS_WORDS = [
    "schools are closed", "school is closed", "schools closed", "schools will be closed",
    "school will be closed", "schools will remain closed", "holiday declared", "exams are cancelled",
    "exams cancelled", "exam is cancelled", "breaking news", "government has announced", "govt has announced",
    "government announced", "will be deleted", "will be banned", "will be shut down", "will start charging",
    "lockdown", "virus", "kidnappers", "kidnapping gang", "earthquake is coming", "bad luck",
    "doctors are hiding", "they dont want you to know", "before its too late", "before it gets deleted",
    "band rahenge", "band rahega", "sarkar ne",
    "बंद रहेंगे", "बंद रहेगा", "सरकार ने",
]

# 🚩 Stranger alert: strangers online often use sweet, "sugar-coated" words to trick children.
# They do 3 things: 1. ask the child to keep SECRETS from their parents,
#                   2. say very SWEET things (flattery, gifts),
#                   3. ASK for private things (school, address, photos, meeting up).
# A secret from parents is always a warning sign on its own.
# Sweet words alone are not (friends are sweet too), so I need SWEET + ASK, or 2 ASKS.
SECRET_WORDS = [
    "dont tell your parents", "dont tell ur parents", "dont tell your mom", "dont tell ur mom", "dont tell your mum", "dont tell your dad",
    "dont tell your mummy", "dont tell your papa", "dont tell your family", "dont tell your teacher",
    "your parents dont need to know", "your parents wont understand", "our little secret",
    "delete this chat", "delete our chat", "delete these messages", "delete my messages",
    "mummy papa ko mat batana", "parents ko mat batana", "ghar pe mat batana", "ghar par mat batana",
    "मम्मी पापा को मत बताना", "घर पर मत बताना", "किसी को मत बताना",
]
SWEET_WORDS = [
    "you are so mature", "mature for your age", "you are so special", "you are special to me",
    "only i understand you", "nobody understands you like i do", "you can trust me",
    "i will buy you", "i will give you", "i can give you", "free robux", "free skins",
    "you are so pretty", "you are so cute", "you are my best friend", "i care about you more",
    "tum bahut special ho", "tum bahut mature ho",
]
ASK_WORDS = [
    "which school", "what school", "where do you live", "your address", "ur address", "send your location",
    "send me a photo", "send me a pic", "send me a selfie", "send a photo", "send a pic", "send pics",
    "are you alone", "home alone", "lets meet", "meet me", "can we meet", "meet up",
    "how old are you", "whats your age", "add me on snapchat", "video call me", "call me at night",
    "kaunse school", "kahan rehte ho", "photo bhejo", "pic bhejo", "akele ho", "milte hain",
    "कौन से स्कूल", "कहाँ रहते हो", "फोटो भेजो", "अकेले हो",
]

# Helplines in India (shown when someone sounds very sad)
HELPLINES = [
    ["Tele-MANAS (free mental health helpline, 24x7)", "14416"],
    ["Childline (for anyone under 18)", "1098"],
    ["Cyber Crime helpline (scams, threats, blackmail)", "1930"],
    ["Emergency", "112"],
]


# ---------- Helper functions ----------

def squash(text):
    # Removes double letters, so "stuuupid" becomes "stupid".
    # I do this to BOTH the message and my word list, so they still match.
    result = ""
    for letter in text:
        if result == "" or letter != result[-1]:
            result = result + letter
    return result


def clean_message(message):
    # Makes the message easy to search.
    text = message.lower()

    # People write 1d10t instead of idiot, so I change numbers back to letters
    text = text.replace("0", "o")
    text = text.replace("1", "i")
    text = text.replace("3", "e")
    text = text.replace("4", "a")
    text = text.replace("5", "s")
    text = text.replace("@", "a")
    text = text.replace("$", "s")

    # Remove apostrophes: "can't" becomes "cant" (phones often type ’ instead of ')
    text = text.replace("'", "")
    text = text.replace("’", "")

    # Change punctuation into spaces ("L + ratio" becomes "l ratio")
    for mark in ".,!?;:\"()-_+&/":
        text = text.replace(mark, " ")

    return text


def expand_short_forms(text):
    # Changes "ur" to "you are", "u" to "you" and so on.
    new_words = []
    for word in text.split():
        if word in SHORT_FORMS:
            new_words.append(SHORT_FORMS[word])
        else:
            new_words.append(word)
    return " ".join(new_words)


def has_phrase(text, phrase):
    # Checks if a word or sentence is in the text as WHOLE words.
    # This way "fat" does NOT match "father".
    padded_text = " " + squash(expand_short_forms(text)) + " "
    padded_phrase = " " + squash(expand_short_forms(phrase)) + " "
    return padded_phrase in padded_text


def star_match(word, bad_word):
    # Checks words like "st*pid", where * hides a letter.
    if len(word) != len(bad_word):
        return False
    for i in range(len(word)):
        if word[i] != "*" and word[i] != bad_word[i]:
            return False
    return True


# ---------- The 4 main jobs ----------

def find_sad_words(message):
    text = clean_message(message)
    found = []
    for phrase in SAD_WORDS:
        if has_phrase(text, phrase):
            found.append(phrase)
    return found


def find_mean_words(message):
    text = clean_message(message)
    found = []

    # 1. Normal check
    for bad in MEAN_WORDS:
        if has_phrase(text, bad):
            found.append(bad)

    # 2. "you are so ___" sentences
    for start in MEAN_STARTS:
        for ending in MEAN_ENDINGS:
            if has_phrase(text, start + " " + ending):
                found.append(start + " " + ending)

    # 3. Gen Z slang
    for slang in GENZ_WORDS:
        if has_phrase(text, slang):
            found.append(slang)

    # 4. Mean emojis (I search the original message, because emojis can touch words)
    for emoji in MEAN_EMOJIS:
        if emoji in message:
            found.append(emoji)

    # 5. Words with stars, like "st*pid"
    for word in text.split():
        if "*" in word:
            for bad in MEAN_WORDS:
                if star_match(word, bad):
                    found.append(bad)

    # 6. Spaced out letters, like "s t u p i d"
    #    I join all the single letters together and check that word.
    single_letters = ""
    for word in text.split():
        if len(word) == 1:
            single_letters = single_letters + word
    if len(single_letters) >= 3:
        for bad in MEAN_WORDS:
            if " " not in bad and squash(bad) in squash(single_letters):
                found.append(bad)

    return found


def find_scam_words(message):
    # Finds words that scam messages use. 2 or more = probably a scam.
    text = clean_message(message)
    found = []
    for phrase in SCAM_WORDS:
        if has_phrase(text, phrase):
            found.append(phrase)
    return found


def find_rumour_words(message):
    # Finds rumours. It must ask people to forward it AND have big news.
    # If only one of them is there, it gives back an empty list.
    text = clean_message(message)
    forward = []
    news = []
    for phrase in FORWARD_WORDS:
        if has_phrase(text, phrase):
            forward.append(phrase)
    for phrase in NEWS_WORDS:
        if has_phrase(text, phrase):
            news.append(phrase)
    if len(forward) > 0 and len(news) > 0:
        return forward + news
    return []


def find_stranger_words(message):
    # Finds the tricks strangers use on children.
    # Warning if: a secret from parents, OR sweet words + asking for something, OR 2 asks.
    # Otherwise it gives back an empty list.
    text = clean_message(message)
    secret = []
    sweet = []
    ask = []
    for phrase in SECRET_WORDS:
        if has_phrase(text, phrase):
            secret.append(phrase)
    for phrase in SWEET_WORDS:
        if has_phrase(text, phrase):
            sweet.append(phrase)
    for phrase in ASK_WORDS:
        if has_phrase(text, phrase):
            ask.append(phrase)
    if len(secret) > 0 or (len(sweet) > 0 and len(ask) > 0) or len(ask) >= 2:
        return secret + sweet + ask
    return []


def hide_private_info(message):
    # Hides emails and phone numbers before the message goes to the AI.
    new_words = []
    for word in message.split():
        digits = 0
        for letter in word:
            if letter.isdigit():
                digits = digits + 1

        if "@" in word and "." in word:
            new_words.append("[email hidden]")
        elif digits >= 5:
            new_words.append("[number hidden]")
        else:
            new_words.append(word)
    return " ".join(new_words)


def is_safe_explanation(ai_text, original_message):
    # The AI's explanation may repeat words from the student's own message
    # (like "'mid' means boring"), but it must not add NEW mean words.
    words_in_message = find_mean_words(original_message)
    # If the message had an emoji like 🤡, the explanation may say its name ("clown")
    for emoji in MEAN_EMOJIS:
        if emoji in original_message:
            words_in_message.append(MEAN_EMOJIS[emoji])
    # If the message had "pagal", the explanation may also say "पागल" or "crazy"
    text = clean_message(original_message)
    for group in SAME_MEANING:
        in_message = False
        for word in group:
            if has_phrase(text, word) or word in original_message:
                in_message = True
        if in_message:
            for word in group:
                words_in_message.append(word)
    for word in find_mean_words(ai_text):
        if word not in words_in_message:
            return False
    return True


def is_safe_to_show(ai_text):
    # The AI's answer should never have mean words in it.
    if len(find_mean_words(ai_text)) == 0:
        return True
    else:
        return False
