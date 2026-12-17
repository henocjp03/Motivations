import sqlite3

DB_NAME = "motivation.db"

MOTIVATIONS_50 = [
    ("MOT-EN-001", "quote", "en", "Discipline beats talent", "You don't need to be the smartest person in the room. You just need to be the one who never quits when things get hard.", "Consistency always outperforms raw talent in the long run.", "Mindset Daily"),
    ("MOT-EN-002", "story", "en", "The Chinese Bamboo", "For five years, you water the bamboo seed and nothing breaks the soil. In reality, beneath the ground, it builds a massive root system. In the sixth year, it shoots up 25 meters in six weeks.", "Massive results take time to grow beneath the surface.", "Folk wisdom"),
    ("MOT-EN-003", "text", "en", "Start before you're ready", "Confidence doesn't come before action. It comes after. By taking the first imperfect step, you prove to your brain that you are capable.", "Action is the fastest cure for self-doubt.", "Mindset Daily"),
    ("MOT-EN-004", "quote", "en", "Win the morning", "If you win the first hour of your day, you set the standard for the next twenty-three. Protect your focus early.", "Your morning routine dictates your daily momentum.", "Mindset Daily"),
    ("MOT-EN-005", "text", "en", "Boredom is the barrier", "Anyone can work when they feel inspired. The real separator is who shows up on a random Tuesday when they feel nothing at all.", "Show up even when motivation disappears.", "Mindset Daily"),
    ("MOT-EN-006", "quote", "en", "Standards over wishes", "You don't get what you wish for. You get what you tolerate and what you build habits for every single day.", "Raise your daily standards to change your results.", "Mindset Daily"),
    ("MOT-EN-007", "story", "en", "The Stonecutter", "A stonecutter hammers at a rock a hundred times without a single crack. On the hundred-and-first blow, it splits in two. It wasn't that last blow that did it, but all that had gone before.", "Never underestimate the power of accumulated effort.", "Jacob Riis"),
    ("MOT-EN-008", "text", "en", "Silence the noise", "You don't need to announce every plan. Work quietly, let your execution make the noise, and reveal the result when it's undeniable.", "Quiet execution beats loud announcements.", "Mindset Daily"),
    ("MOT-EN-009", "quote", "en", "Hard choices, easy life", "Easy choices lead to a hard life. Hard choices lead to an easy life. Choose your difficulty wisely today.", "Short-term discomfort buys long-term freedom.", "Jerzy Gregorek"),
    ("MOT-EN-010", "text", "en", "Momentum compounds", "A 1% improvement every day doesn't look dramatic in a week. Over a year, it makes you unrecognizable to your past self.", "Small daily wins create exponential growth.", "Mindset Daily"),
    ("MOT-EN-011", "quote", "en", "Own the outcome", "The moment you stop blaming circumstances, luck, or other people, you get 100% of your power back.", "Radical responsibility is the foundation of growth.", "Mindset Daily"),
    ("MOT-EN-012", "text", "en", "Clarity through motion", "Overthinking keeps you trapped in loops. You can't think your way into a new life—you have to act your way into it.", "Do something concrete to break overthinking.", "Mindset Daily"),
    ("MOT-EN-013", "quote", "en", "Protect your energy", "Not every argument deserves your voice. Not every distraction deserves your screen time. Guard your attention like it's currency.", "Your focus is your most valuable asset.", "Mindset Daily"),
    ("MOT-EN-014", "story", "en", "The Two Wolves", "An elder explains that inside every person two wolves fight: one is fear and doubt, the other is courage and purpose. Which one wins? The one you feed.", "What you focus on grows stronger.", "Cherokee parable"),
    ("MOT-EN-015", "text", "en", "Outlast the dip", "Every ambitious project hits a valley where progress slows and excitement fades. Most people quit there. If you just stay in the game, you win by default.", "Persistence outlasts temporary setbacks.", "Mindset Daily"),
    ("MOT-EN-016", "quote", "en", "Be your own proof", "Self-trust is built by keeping the promises you make to yourself when nobody else is watching.", "Keep small promises to build unshakable confidence.", "Mindset Daily"),
    ("MOT-EN-017", "text", "en", "Comfort is a slow trap", "The danger isn't failing catastrophically. The real danger is settling for 'good enough' until five years vanish.", "Discomfort is the price of evolution.", "Mindset Daily"),
    ("MOT-EN-018", "quote", "en", "Fall forward", "Mistakes are only failures if you refuse to extract the lesson. Every setback is paid-for data.", "Treat every mistake as feedback, not defeat.", "Mindset Daily"),
    ("MOT-EN-019", "text", "en", "Simplify to amplify", "You don't need ten goals. You need one priority that moves the needle and the ruthless discipline to ignore the rest.", "Focus on fewer things to achieve bigger results.", "Mindset Daily"),
    ("MOT-EN-020", "quote", "en", "Earn your rest", "True rest feels incredible after real effort. Do the hard thing first, then enjoy the peace without guilt.", "Effort gives value to rest.", "Mindset Daily"),
    ("MOT-EN-021", "text", "en", "Your environment votes", "If you have to rely on pure willpower every hour, your environment is working against you. Make the right habit the easiest path.", "Design your space to make focus automatic.", "Mindset Daily"),
    ("MOT-EN-022", "quote", "en", "Never miss twice", "One off day is normal. Two in a row is the start of a new bad habit. Reset immediately tomorrow.", "Bouncing back fast matters more than perfection.", "Mindset Daily"),
    ("MOT-EN-023", "story", "en", "The Empty Boat", "If a boat hits yours on a foggy river, you get angry—until you realize it's empty. Most obstacles aren't personal attacks; they're just empty boats.", "Detach your ego from daily frustrations.", "Zhuangzi"),
    ("MOT-EN-024", "text", "en", "Energy follows action", "Waiting until you feel energized is backwards. Walk for five minutes, open the file, write one line—the energy arrives once you start.", "Motion creates motivation, not the other way around.", "Mindset Daily"),
    ("MOT-EN-025", "quote", "en", "Think in decades", "People overestimate what they can do in a month and wildly underestimate what they can build in five focused years.", "Patience combined with intensity is unstoppable.", "Mindset Daily"),
    ("MOT-EN-026", "text", "en", "Respect the process", "Obsessing over the trophy makes every training day feel miserable. Fall in love with the craft and the trophy becomes a side effect.", "Focus on the input, let the output follow.", "Mindset Daily"),
    ("MOT-EN-027", "quote", "en", "Say no faster", "Every time you say yes to something mediocre, you're saying no to something extraordinary.", "Protect your calendar ruthlessly.", "Mindset Daily"),
    ("MOT-EN-028", "text", "en", "Pressure is a privilege", "Feeling nervous before something big doesn't mean you're weak. It means you're stepping into an arena that matters.", "Reframe nerves as readiness.", "Mindset Daily"),
    ("MOT-EN-029", "quote", "en", "Build skills, not excuses", "A problem that looks impossible today is usually just a skill you haven't learned yet. Go learn it.", "Skills shrink obstacles.", "Mindset Daily"),
    ("MOT-EN-030", "text", "en", "The rule of one more", "When your brain tells you you're done, do one more rep, read one more page, or write one more line. That's where growth actually lives.", "Push slightly past your first mental limit.", "Mindset Daily"),
    ("MOT-EN-031", "quote", "en", "Direction beats speed", "Moving fast in the wrong direction just gets you lost faster. Pause, verify your compass, then sprint.", "Check your direction before accelerating.", "Mindset Daily"),
    ("MOT-EN-032", "text", "en", "Upgrade your circle", "You absorb the mindset, vocabulary, and ambition of the people around you. Spend time with builders.", "Your circle shapes your ceiling.", "Mindset Daily"),
    ("MOT-EN-033", "quote", "en", "Stay calm under fire", "Panic never solved a single problem. Breathe, assess the facts, pick the next logical move, and execute.", "Calmness is a superpower in chaos.", "Mindset Daily"),
    ("MOT-EN-034", "story", "en", "The Lighthouse", "A lighthouse doesn't run around the ocean looking for ships to save. It just stands firm and keeps its light bright. Be steady.", "Consistency makes you reliable and powerful.", "Mindset Daily"),
    ("MOT-EN-035", "text", "en", "Done beats perfect", "A finished, imperfect project teaches you ten times more than a flawless idea living in your head.", "Ship your work and iterate.", "Mindset Daily"),
    ("MOT-EN-036", "quote", "en", "Don't negotiate with laziness", "When the alarm rings or the timer starts, negotiation is how you lose. Count to three and move.", "Cut the debate and execute immediately.", "Mindset Daily"),
    ("MOT-EN-037", "text", "en", "Your future self is watching", "Every habit you repeat today is a vote for the person you'll become next year. Vote wisely.", "Act like the person you want to become.", "Mindset Daily"),
    ("MOT-EN-038", "quote", "en", "Master the basics", "People look for secret shortcuts when they haven't even mastered sleep, deep focus, and consistency.", "Fundamentals win championships.", "Mindset Daily"),
    ("MOT-EN-039", "text", "en", "Turn envy into fuel", "When someone achieves what you want, don't hate it. Study how they did it—they just proved it's possible.", "Use other people's success as proof of concept.", "Mindset Daily"),
    ("MOT-EN-040", "quote", "en", "Keep your word", "Reputation is built in drops and lost in buckets. Do what you say you're going to do, every time.", "Integrity is the ultimate long-term advantage.", "Mindset Daily"),
    ("MOT-EN-041", "text", "en", "Delete the victim script", "Things happen that aren't your fault, but how you respond is always your responsibility. Take the wheel.", "Own your response to everything.", "Mindset Daily"),
    ("MOT-EN-042", "quote", "en", "Embrace the boring middle", "The start is exciting. The finish is glorious. The middle is where legends are quietly forged.", "Master the unglamorous middle.", "Mindset Daily"),
    ("MOT-EN-043", "text", "en", "Ask better questions", "Instead of asking 'Why is this happening to me?', ask 'What is this teaching me and how do I use it?'", "Better questions produce better actions.", "Mindset Daily"),
    ("MOT-EN-044", "quote", "en", "Action cures fear", "Inaction feeds anxiety. Even a tiny step forward instantly shrinks the monster in your head.", "Take one small step to dissolve fear.", "Mindset Daily"),
    ("MOT-EN-045", "text", "en", "Be dangerously consistent", "Intensity impresses people for a week. Consistency changes your entire life over a year.", "Reliability beats occasional bursts of genius.", "Mindset Daily"),
    ("MOT-EN-046", "quote", "en", "No one is coming", "No magic rescue is on the way. That sounds scary until you realize it means you hold the pen.", "You are the author of your next chapter.", "Mindset Daily"),
    ("MOT-EN-047", "text", "en", "Learn fast, adapt faster", "The world rewards people who can absorb new information quickly and apply it without ego.", "Adaptability is modern survival.", "Mindset Daily"),
    ("MOT-EN-048", "quote", "en", "Create before you consume", "Spend the first hour building something instead of scrolling through what everyone else built.", "Prioritize creation over consumption.", "Mindset Daily"),
    ("MOT-EN-049", "text", "en", "Respect your time", "Money can be earned back. Time is strictly one-way. Spend it on people and missions that matter.", "Time is your only non-renewable resource.", "Mindset Daily"),
    ("MOT-EN-050", "quote", "en", "Stay hungry, stay grounded", "Celebrate your wins, appreciate how far you've come, then raise the bar for the next climb.", "Gratitude for the past, ambition for the future.", "Mindset Daily"),
]


def seed():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.executemany("""
        INSERT OR IGNORE INTO contenus (code_unique, type, langue, titre, contenu, resume, auteur)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, MOTIVATIONS_50)

    conn.commit()
    total = cursor.execute("SELECT COUNT(*) FROM contenus WHERE langue = 'en'").fetchone()[0]
    conn.close()
    print(f"Succès ! Tu as maintenant {total} motivations en anglais dans '{DB_NAME}'.")


if __name__ == "__main__":
    seed()