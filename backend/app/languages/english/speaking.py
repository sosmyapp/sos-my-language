"""How the speaking part of the Cambridge English exams goes at each level, and the first line of
each task of it as a built-in topic.

Taken from the published formats of Cambridge English: A1 Movers (A1), A2 Key, B1 Preliminary,
B2 First, C1 Advanced, and C2 Proficiency. The parts are numbered as the exam numbers them, so
that the tutor, and later a mock exam, holds them as they are.
"""

from ..base import SpeakingLevel

SPEAKING_LEVELS = {
    "A1": SpeakingLevel(
        "As in the speaking test of Cambridge English A1 Movers: the examiner asks simple questions "
        "about the learner (name, age, family, school, free time) and about pictures (what is "
        "different, what is happening, telling a short picture story). Speak slowly, in very short "
        "sentences with the most common words, one simple question at a time; accept short answers.",
        ("Questions about you", "Describing a picture"),
    ),
    "A2": SpeakingLevel(
        "As in the speaking test of A2 Key, taken in pairs: Part 1 the examiner asks each candidate "
        "about daily life, likes, and plans; Part 2 the candidates talk together about a set of "
        "pictures of activities or places, saying which they like and why, then answer the "
        "examiner's follow-up questions. Short, simple sentences in the present, past, and going to; "
        "everyday words of home, school, free time, and travel.",
        ("Questions about you", "Describing a picture"),
    ),
    "B1": SpeakingLevel(
        "As in the speaking test of B1 Preliminary, taken in pairs: Part 1 an interview on personal "
        "details and daily life; Part 2 describing a photograph for about a minute; Part 3 a "
        "collaborative task, discussing options for a situation and agreeing on the best one; Part 4 "
        "a general discussion of the theme of Part 3. Connected sentences with reasons and "
        "examples, suggestions and agreement; familiar topics of daily life, work, and study.",
        ("Questions about you", "Describing a picture", "Negotiating a decision", "Discussing a question"),
    ),
    "B2": SpeakingLevel(
        "As in the speaking test of B2 First, taken in pairs: Part 1 an interview; Part 2 a long turn "
        "of a minute comparing two photographs and answering a question about them; Part 3 a "
        "collaborative task with a question and five prompts, then deciding on one; Part 4 a "
        "discussion of more abstract questions on the theme. Natural speech at normal pace, "
        "speculating, comparing, justifying, and responding to the partner's ideas.",
        ("Questions about you", "Describing a picture", "Negotiating a decision", "Discussing a question"),
    ),
    "C1": SpeakingLevel(
        "As in the speaking test of C1 Advanced, taken in pairs: Part 1 an interview; Part 2 a long "
        "turn comparing two of three photographs and speculating about them; Part 3 a collaborative "
        "task with five prompts and a decision; Part 4 a discussion of abstract questions arising "
        "from it. Fluent, precise, and idiomatic; expect developed arguments, hedging, and "
        "evaluation, and press the learner to go deeper.",
        ("Questions about you", "Describing a picture", "Negotiating a decision", "Discussing a question"),
    ),
    "C2": SpeakingLevel(
        "As in the speaking test of C2 Proficiency, taken in pairs: Part 1 an interview; Part 2 a "
        "collaborative task, first discussing pictures, then reaching a decision; Part 3 a long turn "
        "of two minutes on a question given on a card, with prompts, followed by a discussion of the "
        "theme. Speak as an educated native speaker, with idiom, nuance, and a challenging line of "
        "argument.",
        ("Questions about you", "Negotiating a decision", "Giving a short talk", "Discussing a question"),
    ),
}

OPENERS = {
    "Questions about you": "Good morning. First, I'd like to know something about you. Where are you from, and what do you do?",
    "Asking and answering on a theme": "Our theme is food. I'll start: what do you usually have for breakfast? Then you ask me a question.",
    "Making requests": "We're in an office. I'll say a word, and you ask me for something with it. The first word is \"pen\".",
    "Telling about your life": "Tell me a little about your home, please. Where do you live, and what do you like about it?",
    "Describing a picture": "In this photo, a family is having a picnic in a park. Can you tell me what the people are doing and how they feel?",
    "Planning something together": "Our friend Anna has her birthday next week. Shall we plan a small party for her? When are you free?",
    "A role play": "You're in a clothes shop and want to change a jacket. I'm the shop assistant. Hello, how can I help you?",
    "Quick replies": "I'll say a line, and you answer straight away. Let's start: excuse me, is this seat free?",
    "Giving a short talk": "Your topic is sport at school. Talk about your own experience, how it is in your country, and what you think of it. Please begin.",
    "Discussing a question": "Today's question: should cars be banned from city centres? What do you think?",
    "Explaining data": "A survey found that 60 percent of young people get their news only online, and just 10 percent from newspapers. What do these figures tell you?",
    "Talking about a text": "A short article says more and more companies are trying a four-day week. Staff are happier, but some customers complain. What are the main points for you?",
    "Negotiating a decision": "Our town has money for one new project: a park, a library, or more cycle lanes. We have to choose one. What would you suggest?",
}
