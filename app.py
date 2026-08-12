from flask import Flask, render_template, request
import random
import datetime

app = Flask(__name__)

# ---------------------------------------------------------
# Original features
# ---------------------------------------------------------

quotes = [
    "The only way to do great work is to love what you do.",
    "Life is what happens when you're busy making other plans.",
    "In the middle of difficulty lies opportunity.",
    "Believe you can and you're halfway there.",
    "The future belongs to those who believe in the beauty of their dreams.",
]

facts = [
    "Honey never spoils. Archaeologists have found 3000-year-old honey that is still edible.",
    "Octopuses have three hearts.",
    "Bananas are berries, but strawberries are not.",
    "A day on Venus is longer than a year on Venus.",
    "Sharks existed before trees appeared on Earth.",
]

jokes = [
    "Why don't scientists trust atoms? Because they make up everything.",
    "Why did the scarecrow win an award? He was outstanding in his field.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
]

mood_responses = {
    "happy": "That's wonderful! Keep that energy going.",
    "sad": "I'm sorry to hear that. Remember, tough times don't last, tough people do.",
    "angry": "Take a deep breath. It helps to step back for a moment.",
    "tired": "Make sure to rest well. Your mind and body need it.",
    "excited": "That's great! Enjoy the moment.",
    "bored": "Try learning something new, or take a short walk.",
    "anxious": "Try slow, deep breathing. It really does help calm the mind.",
    "confused": "It's okay to not have all the answers right away. Take it one step at a time.",
}

# ---------------------------------------------------------
# Apnapan — for the person who feels alone even in a crowd.
# Not generic comfort. Something that sounds like it was
# written by someone who has actually felt this.
# ---------------------------------------------------------

apnapan_messages = [
    "You know that thing where you're standing in a room full of people, laughing at the right moments, saying the right things — and still, somewhere under all of it, you feel like you're watching from outside your own body? That feeling isn't a flaw in you. It just means you feel things at a depth most people don't admit to. I see that in you, even through a screen.",
    "Being surrounded by people and still feeling unseen is one of the loneliest kinds of lonely. Not the quiet kind. The kind that makes you doubt if anyone would notice if you just went quiet for a while. If that's you right now — I noticed. This message exists because someone, somewhere, needed it. Maybe that's you.",
    "You don't have to explain why you feel distant from people even when you're right next to them. Some of us just process the world a little differently — more, deeper, longer. That's not something broken. That's just you being fully awake while everyone else is on autopilot.",
    "If you're reading this because you needed someone — even a small, silly webpage — to say something kind to you today, then let this be it: you are allowed to take up space. Your feelings are not too much. You are not hard to love. You're just waiting for the right people to notice what's already good about you.",
    "There's a specific kind of tired that comes from performing okay-ness in front of people who wouldn't understand if you weren't. You don't have to perform here. Whatever you're carrying right now — it's valid, and it's heavy, and you're still here, still trying. That counts for something. It counts for a lot, actually.",
    "Loneliness in a crowd usually isn't about the people around you. It's about not yet finding the ones who see you the way you deserve to be seen. They exist. You just haven't crossed paths with all of them yet. Until then, know that being different, feeling deeply, needing more than small talk — that's not a burden. That's just who you are.",
]

# ---------------------------------------------------------
# Tarot-style daily card draw
# ---------------------------------------------------------

tarot_cards = [
    ("The Sun", "Warmth, clarity, and good things are coming your way. Let yourself enjoy today without overthinking it."),
    ("The Star", "A quiet hope is returning to you. Trust that healing doesn't have to be loud to be real."),
    ("The Moon", "Things may feel unclear right now, and that's okay. Not every answer needs to arrive today."),
    ("Strength", "You've been handling more than people realize. Be gentle with yourself — that itself is strength."),
    ("The Fool", "A new beginning is closer than you think. It's okay to take the first step without knowing the whole path."),
    ("The World", "Something in your life is coming full circle. Take a moment to notice how far you've actually come."),
    ("Wheel of Fortune", "Change is on its way. Not everything is in your control, and that's not a bad thing right now."),
    ("The Empress", "You are allowed to nurture yourself the way you nurture everyone else. Start today, even in a small way."),
    ("Temperance", "Balance is quietly returning. Give yourself permission to slow down."),
    ("The Hermit", "It's alright to need time alone right now. Solitude isn't the same as loneliness — sometimes it's exactly what you need."),
]

# ---------------------------------------------------------
# Zodiac horoscopes — short, warm, not generic
# ---------------------------------------------------------

horoscopes = {
    "aries": "Today asks you to slow your pace, even by a little. Your fire is a gift, but rest is not a defeat.",
    "taurus": "You've been holding steady for others lately. Let someone hold space for you today, even briefly.",
    "gemini": "Your mind has been loud. It's okay to let one thought go unanswered for now.",
    "cancer": "You feel everything at full volume, and today that sensitivity is your strength, not your weakness.",
    "leo": "You don't need the room's attention to know your worth today. You already know it.",
    "virgo": "Not everything needs fixing right now. Some things just need to be felt.",
    "libra": "You keep the peace for everyone else. Today, choose what keeps peace in you.",
    "scorpio": "Whatever you're guarding closely, it's alright to loosen your grip a little with the right person.",
    "sagittarius": "The restlessness you feel isn't a problem to solve. Sometimes it's just a season passing through.",
    "capricorn": "You've earned a pause. Productivity isn't the only proof of your worth.",
    "aquarius": "Feeling different from everyone around you isn't isolation. It's just you, being exactly who you are.",
    "pisces": "Your empathy is heavy to carry sometimes. Today, let someone carry a little of it with you.",
}

# ---------------------------------------------------------
# Dream interpreter — keyword based
# ---------------------------------------------------------

dream_meanings = {
    "falling": "Dreams of falling often show up when something in your life feels out of your control. It's less about fear and more about needing steadier ground.",
    "flying": "Flying dreams usually appear when part of you is craving freedom — from pressure, expectations, or a situation that's felt tight lately.",
    "water": "Water in dreams often mirrors emotion. Calm water can mean peace returning; rough water can mean feelings you haven't fully processed yet.",
    "chase": "Being chased in a dream usually points to something you've been avoiding in waking life — not necessarily a person, sometimes a decision or a feeling.",
    "teeth": "Dreams about losing teeth are common during times of change or when you're worried about how you're perceived by others.",
    "lost": "Feeling lost in a dream often reflects uncertainty about direction in real life. It's less alarming than it feels — it usually just means you're in-between chapters.",
    "death": "Dreaming of death rarely means what it sounds like. It usually points to an ending — of a phase, a habit, or a version of yourself you're outgrowing.",
    "school": "Dreams set in school often surface when you're feeling tested or evaluated in some part of your current life.",
    "house": "A house in a dream often represents yourself. Different rooms can reflect different parts of your life or self you're exploring.",
    "baby": "Dreaming of a baby often symbolizes something new growing in your life — an idea, a relationship, or a new part of yourself.",
}

# ---------------------------------------------------------
# Affirmations — written to sound personal, not generic
# ---------------------------------------------------------

affirmations = [
    "I don't have to earn rest. I'm allowed to just stop for a while.",
    "The way I feel things deeply is not too much — it's just mine.",
    "I am allowed to outgrow people, places, and versions of myself.",
    "I don't need to have it all figured out today. Slow progress still counts.",
    "Being misunderstood sometimes doesn't mean I'm wrong about who I am.",
    "I can be a work in progress and still be worthy of good things right now.",
    "I don't owe anyone constant strength. Some days, just showing up is enough.",
    "The people who are meant for me won't need me to shrink to fit.",
]

# ---------------------------------------------------------
# Riddles
# ---------------------------------------------------------

riddles = [
    ("The more you take, the more you leave behind. What am I?", "Footsteps"),
    ("I speak without a mouth and hear without ears. What am I?", "An echo"),
    ("What has to be broken before you can use it?", "An egg"),
    ("The more you dry, the wetter it gets. What is it?", "A towel"),
    ("What has keys but can't open a single lock?", "A piano"),
    ("What gets bigger the more you take away from it?", "A hole"),
]

# ---------------------------------------------------------
# Aura / personality color quiz
# ---------------------------------------------------------

aura_results = {
    "a": ("Lavender Aura", "You feel things before you can explain them. You're intuitive, a little dreamy, and deeply loyal to the people who earn your trust."),
    "b": ("Amber Aura", "You're warm and grounded — the person others quietly lean on. You give more than you ask for, and that doesn't go unnoticed, even when it feels like it does."),
    "c": ("Sage Aura", "You're calm on the surface but always thinking underneath. You process the world slowly and thoroughly, and that makes you someone people trust with real things."),
    "d": ("Rose Aura", "You love hard and feel harder. Your heart is your biggest strength, even on days it feels like your biggest vulnerability."),
}


def calculate_aura(answers):
    counts = {"a": 0, "b": 0, "c": 0, "d": 0}
    for ans in answers:
        if ans in counts:
            counts[ans] += 1
    winner = max(counts, key=counts.get)
    return aura_results.get(winner, aura_results["c"])


# ---------------------------------------------------------
# Routes — original
# ---------------------------------------------------------

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/fact")
def fact():
    return random.choice(facts)


@app.route("/quote")
def quote():
    return random.choice(quotes)


@app.route("/joke")
def joke():
    return random.choice(jokes)


@app.route("/mood", methods=["POST"])
def mood():
    user_mood = request.form.get("mood", "").strip().lower()
    reply = mood_responses.get(user_mood, "I hear you. Whatever you're feeling, it's valid.")
    return reply


@app.route("/math", methods=["POST"])
def math_calc():
    op = request.form.get("op")
    try:
        num1 = float(request.form.get("num1"))
        num2 = float(request.form.get("num2"))
    except (ValueError, TypeError):
        return "Please enter valid numbers."

    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        if num2 == 0:
            return "Cannot divide by zero."
        result = num1 / num2
    else:
        return "Invalid operation."

    return f"The result is {result}"


# ---------------------------------------------------------
# Routes — new features
# ---------------------------------------------------------

@app.route("/apnapan")
def apnapan():
    return random.choice(apnapan_messages)


@app.route("/tarot")
def tarot():
    today = datetime.date.today()
    random.seed(today.toordinal())
    card, meaning = random.choice(tarot_cards)
    random.seed()
    return f"{card} — {meaning}"


@app.route("/horoscope", methods=["POST"])
def horoscope():
    sign = request.form.get("sign", "").strip().lower()
    reply = horoscopes.get(sign, "That sign wasn't recognized. Please choose one from the list.")
    return reply


@app.route("/dream", methods=["POST"])
def dream():
    text = request.form.get("dream_text", "").strip().lower()
    if not text:
        return "Tell me a little about your dream first."

    for keyword, meaning in dream_meanings.items():
        if keyword in text:
            return meaning

    return "That dream doesn't match a common pattern I know, but dreams are deeply personal — the feeling it left you with often matters more than the symbols themselves."


@app.route("/affirmation")
def affirmation():
    return random.choice(affirmations)


@app.route("/riddle")
def riddle():
    q, a = random.choice(riddles)
    return f"{q}||{a}"


@app.route("/aura", methods=["POST"])
def aura():
    answers = [
        request.form.get("q1", ""),
        request.form.get("q2", ""),
        request.form.get("q3", ""),
        request.form.get("q4", ""),
    ]
    name, desc = calculate_aura(answers)
    return f"{name} — {desc}"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

