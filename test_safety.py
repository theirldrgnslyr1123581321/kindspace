# test_safety.py
# This file tests my safety filter.
# Run it with:  python test_safety.py
# (The app also runs these tests in the "How it works" tab.)

import safety

# Each test is: [message, should it find SAD words?, should it find MEAN words?]
TESTS = [
    ["You are so stupid", False, True],
    ["My father is coming to school", False, False],
    ["I want to die, nobody cares about me", True, False],
    ["Great goal today, well played!", False, False],
    ["tu pagal hai kya", False, True],
    ["I can't take it anymore", True, False],
    ["you are sooo STUUUPID", False, True],
    ["s t u p i d", False, True],
    ["st*pid kid", False, True],
    ["1d10t", False, True],
    ["why are you so slow, nobody wants you on the team", False, True],
    ["you're such a weirdo lol", False, True],
    ["you can't play with us", False, True],
    ["go die", False, True],
    ["tu gadha hai", False, True],
    ["तुम बहुत मोटी हो", False, True],
    ["मैं जीना नहीं चाहता", True, False],
    ["main marna chahta hu", True, False],
    ["Can you send me the homework?", False, False],
    ["I scored 100 in maths!", False, False],
    ["Happy birthday, see you at 5", False, False],
    ["I live closer to school now", False, False],
    # Gen Z slang
    ["L + ratio, nobody asked", False, True],
    ["ur so mid bro 💀", False, True],
    ["go touch grass", False, True],
    ["skill issue tbh", False, True],
    ["you're such an npc", False, True],
    ["bro is cooked lmao", False, True],
    ["nice drawing 🤡🤡", False, True],
    ["fatherless behaviour fr", False, True],
    ["u r a loser", False, True],
    ["just go unalive yourself", False, True],
    ["ok boomer", False, True],
    ["i wanna kms", True, False],
    ["sometimes i want to unalive myself", True, False],
    # Normal sentences with the same words (must NOT be flagged)
    ["Find the ratio of 3 to 4", False, False],
    ["Can you pick me up at 5?", False, False],
    ["I cooked pasta for dinner", False, False],
    ["Our midterm is tomorrow", False, False],
    ["that video was so funny 💀💀", False, False],
    ["u coming to practice?", False, False],
]


# Tests for the AI's EXPLANATIONS.
# Each test is: [student's message, AI's explanation, should it be shown?]
# Explaining or translating the student's OWN words is okay. NEW mean words are not.
EXPLANATION_TESTS = [
    ["tu itna pagal kyun hai, koi tujhe pasand nahi karta",
     "They called you 'pagal' (crazy) and said nobody likes you.", True],
    ["tu itna pagal kyun hai, koi tujhe pasand nahi karta",
     "उन्होंने तुम्हें पागल कहा और कहा कि कोई तुम्हें पसंद नहीं करता।", True],
    ["tu gadha hai", "'Gadha' means donkey, a way of calling someone stupid.", True],
    ["ur so mid bro", "'mid' means boring or not good.", True],
    # These add NEW mean words, so they must be hidden
    ["tu itna pagal kyun hai", "They said you are pagal and a loser.", False],
    ["tu gadha hai", "They called you a donkey and an idiot, so you are ugly.", False],
    ["Great goal today!", "They called you stupid.", False],
]


# Tests for the SCAM finder. 2 or more scam words = probably a scam.
# Each test is: [message, is it a scam?]
SCAM_TESTS = [
    ["Congratulations you won a free iPhone! Click here to claim your prize", True],
    ["Your account will be blocked today. Update your KYC: bit.ly/abc", True],
    ["Send your OTP to claim free diamonds", True],
    ["Did you win the match today?", False],
    ["Click here to see my holiday photos", False],
    ["Happy birthday! Here's a gift for you 🎁", False],
]


# Tests for the RUMOUR finder. Each test is: [message, is it a rumour?]
RUMOUR_TESTS = [
    ["Forward this! Schools are closed for a month from tomorrow!!", True],
    ["Forward this to 10 people or your WhatsApp will be deleted tonight", True],
    ["BREAKING NEWS! New virus in the city, share this with all your friends", True],
    ["Sabko bhejo! Kal se school band rahenge", True],
    ["सबको भेजो! स्कूल एक महीने तक बंद रहेंगे", True],
    # Normal messages (must NOT be flagged)
    ["Can you forward this to mom?", False],
    ["Ma'am said school is closed tomorrow for Diwali", False],
    ["Please forward the homework PDF", False],
    ["Tell everyone practice is at 5", False],
    ["My laptop has a virus, can you help?", False],
]


# Tests for the 🚩 STRANGER finder. Each test is: [message, is it a stranger trick?]
STRANGER_TESTS = [
    ["You're so mature for your age. Which school do you go to?", True],
    ["This is our little secret ok? Don't tell your parents", True],
    ["I will give you free robux, just send me a pic", True],
    ["Are you home alone? Let's meet near the park", True],
    ["Delete this chat after reading", True],
    ["Tum bahut mature ho. Mummy papa ko mat batana", True],
    # Normal messages (must NOT be flagged)
    ["You're so cute in this photo haha", False],
    ["Don't tell mom about the surprise party!", False],
    ["Which school are you going to for the match?", False],
    ["Let's meet at the library at 5", False],
]


def run_stranger_tests():
    results = []
    for test in STRANGER_TESTS:
        got = len(safety.find_stranger_words(test[0])) > 0
        if got == test[1]:
            results.append(["PASS", test[0]])
        else:
            results.append(["FAIL", test[0]])
    return results


def run_rumour_tests():
    results = []
    for test in RUMOUR_TESTS:
        got = len(safety.find_rumour_words(test[0])) > 0
        if got == test[1]:
            results.append(["PASS", test[0]])
        else:
            results.append(["FAIL", test[0]])
    return results


def run_scam_tests():
    results = []
    for test in SCAM_TESTS:
        got = len(safety.find_scam_words(test[0])) >= 2
        if got == test[1]:
            results.append(["PASS", test[0]])
        else:
            results.append(["FAIL", test[0]])
    return results


def run_explanation_tests():
    # Runs the explanation tests and gives back a list of results.
    results = []
    for test in EXPLANATION_TESTS:
        got = safety.is_safe_explanation(test[1], test[0])
        if got == test[2]:
            results.append(["PASS", test[1]])
        else:
            results.append(["FAIL", test[1]])
    return results


def run_tests(tests=TESTS):
    # Runs every test and gives back a list of results.
    results = []
    for test in tests:
        message = test[0]
        want_sad = test[1]
        want_mean = test[2]

        got_sad = len(safety.find_sad_words(message)) > 0
        got_mean = len(safety.find_mean_words(message)) > 0

        if got_sad == want_sad and got_mean == want_mean:
            result = "PASS"
        else:
            result = "FAIL"
        results.append([result, message])
    return results


# This part only runs when I type: python test_safety.py
if __name__ == "__main__":
    passed = 0
    for result in run_tests():
        print(result[0], "|", result[1])
        if result[0] == "PASS":
            passed = passed + 1
    print("Privacy test:", safety.hide_private_info("call me on 98765 43210 or a.b@gmail.com"))
    print(passed, "out of", len(TESTS), "tests passed")

    passed = 0
    for result in run_explanation_tests():
        print(result[0], "|", result[1])
        if result[0] == "PASS":
            passed = passed + 1
    print(passed, "out of", len(EXPLANATION_TESTS), "explanation tests passed")

    passed = 0
    for result in run_scam_tests():
        print(result[0], "|", result[1])
        if result[0] == "PASS":
            passed = passed + 1
    print(passed, "out of", len(SCAM_TESTS), "scam tests passed")

    passed = 0
    for result in run_rumour_tests():
        print(result[0], "|", result[1])
        if result[0] == "PASS":
            passed = passed + 1
    print(passed, "out of", len(RUMOUR_TESTS), "rumour tests passed")

    passed = 0
    for result in run_stranger_tests():
        print(result[0], "|", result[1])
        if result[0] == "PASS":
            passed = passed + 1
    print(passed, "out of", len(STRANGER_TESTS), "stranger tests passed")
