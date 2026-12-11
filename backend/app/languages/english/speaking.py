"""How the speaking part of the Cambridge English exams goes at each level, and the first line of
each task of it as a built-in topic.

Taken from Cambridge English's own exam format pages (cambridgeenglish.org, read in December 2026)
of A1 Movers, A2 Key, B1 Preliminary, B2 First, C1 Advanced, and C2 Proficiency. The parts are numbered as the exam numbers them, so
that the tutor, and later a mock exam, holds them as they are.
"""

from ..base import Card, ExamTask, SpeakingLevel

SPEAKING_LEVELS = {
    "A1": SpeakingLevel(
        "Cambridge English A1 Movers",
        "As in the speaking test of Cambridge English A1 Movers, alone with the examiner: Part 1 name"
        " and age, then four differences between two similar pictures, Part 2 telling a picture story"
        " from four pictures after the examiner starts it, Part 3 picking the odd one out of four "
        "pictures and saying why, Part 4 personal questions about school, weekends, friends, and "
        "hobbies. Speak slowly, in very short sentences with the most common words; one simple "
        "question at a time, and accept short answers.",
        {
            "Questions about you": ExamTask(
                "Part 4",
                "Hello! What's your name, and how old are you? Tell me about your school.",
            ),
            "Describing a scene": ExamTask(
                "Part 1",
                "Look at the picture on your card. In my picture, the boy's bike is red. What colour is the "
                "bike in your picture? Then tell me another difference.",
                card=Card(
                    "scene",
                    (
                        "A park on a sunny day",
                        "A boy is riding a blue bike",
                        "A girl is playing with a big brown dog",
                        "Two birds are sitting in a tree",
                        "A man is selling ice creams",
                    ),
                ),
            ),
        },
    ),
    "A2": SpeakingLevel(
        "Cambridge English A2 Key",
        "As in the speaking test of A2 Key, in pairs with two examiners: Part 1 an interview of three"
        " to four minutes, answering questions with factual or personal information; Part 2 a "
        "discussion of five to six minutes about likes and dislikes, giving reasons. Short, simple "
        "sentences in the present, past, and going to; everyday words of home, school, free time, and"
        " travel.",
        {
            "Questions about you": ExamTask(
                "Part 1",
                "Good morning. What's your name? Where do you live, and who do you live with?",
                seconds=240,
            ),
            "Asking and answering on a theme": ExamTask(
                "Part 2",
                "Let's talk about weekend activities. Here are some ideas on your card. Which do you like "
                "best, and why?",
                seconds=360,
                card=Card(
                    "points",
                    (
                        "Weekend activities",
                        "going to the cinema",
                        "playing sports",
                        "going shopping",
                        "visiting a museum",
                        "cooking at home",
                    ),
                ),
            ),
        },
    ),
    "B1": SpeakingLevel(
        "Cambridge English B1 Preliminary",
        "As in the speaking test of B1 Preliminary, in pairs with two examiners: Part 1 an interview "
        "of two minutes giving factual or personal information; Part 2 an extended turn, describing a"
        " colour photograph for about a minute; Part 3 a discussion of four minutes, making and "
        "responding to suggestions, discussing alternatives, and negotiating agreement; Part 4 a "
        "general conversation on likes, dislikes, experiences, opinions, and habits. Connected "
        "sentences with reasons and examples.",
        {
            "Questions about you": ExamTask(
                "Part 1",
                "Hello. Can you tell me what you do in your free time, and how long you've been doing it?",
                seconds=120,
            ),
            "Describing a scene": ExamTask(
                "Part 2",
                "Now I'd like you to talk on your own. Look at the photo on your card, and tell me what you "
                "can see in it.",
                seconds=60,
                card=Card(
                    "scene",
                    (
                        "A family kitchen in the evening",
                        "A father is cutting vegetables",
                        "Two children are setting the table",
                        "A grandmother is stirring a big pot",
                        "There is a birthday cake on the counter",
                    ),
                ),
            ),
            "Negotiating a decision": ExamTask(
                "Part 3",
                "A young man wants to get fitter, but he's very busy. Here are some ideas on your card. Let's"
                " talk about them together, and decide which is best for him.",
                seconds=240,
                card=Card(
                    "points",
                    (
                        "How can a busy young man get fitter?",
                        "cycling to work",
                        "joining a gym",
                        "walking at lunchtime",
                        "exercise videos at home",
                        "football at the weekend",
                    ),
                ),
            ),
            "Discussing a question": ExamTask(
                "Part 4",
                "Do you think people do enough exercise these days? Why or why not?",
                seconds=180,
            ),
        },
    ),
    "B2": SpeakingLevel(
        "Cambridge English B2 First",
        "As in the speaking test of B2 First, in pairs with two examiners: Part 1 an interview of two"
        " minutes on past experiences, present circumstances, and future plans; Part 2 a long turn, "
        "comparing two photographs for one minute without interruption and answering the question "
        "printed with them; Part 3 a collaborative task, discussing a question with written prompts "
        "for two minutes, then making a decision together in one minute; Part 4 a discussion of four "
        "minutes on the topic of Part 3. Natural speech at normal pace, speculating, comparing, and "
        "justifying.",
        {
            "Questions about you": ExamTask(
                "Part 1",
                "First, I'd like to know a bit about you. What are you planning to do in the next few years?",
                seconds=120,
            ),
            "Describing a scene": ExamTask(
                "Part 2",
                "Here are your two photographs. They show people studying in different ways. Compare them, "
                "and say which way of studying might be more effective. You have about a minute.",
                seconds=60,
                card=Card(
                    "scene",
                    (
                        "Photo 1: a student studying alone in a quiet library, surrounded by books",
                        "Photo 2: four students working together around a table in a busy café, with laptops and "
                        "coffee",
                    ),
                ),
            ),
            "Negotiating a decision": ExamTask(
                "Part 3",
                "Your town wants young people to spend more time outdoors. Here are some ideas and a question"
                " on your card. Let's talk about them, and then decide which would attract most young people.",
                seconds=180,
                card=Card(
                    "points",
                    (
                        "What would make young people spend more time outdoors?",
                        "a skate park",
                        "free sports classes",
                        "a music festival",
                        "an outdoor cinema",
                        "community gardens",
                    ),
                ),
            ),
            "Discussing a question": ExamTask(
                "Part 4",
                "Some people say young people spend too much time indoors these days. How far do you agree?",
                seconds=240,
            ),
        },
    ),
    "C1": SpeakingLevel(
        "Cambridge English C1 Advanced",
        "As in the speaking test of C1 Advanced, in pairs with two examiners: Part 1 an interview of "
        "two minutes on interests, studies, or career; Part 2 a long turn, talking about two of three"
        " pictures for one uninterrupted minute, comparing and speculating, with the partner "
        "commenting for about thirty seconds; Part 3 a collaborative task, discussing written prompts"
        " for about two minutes, then answering a further question that needs a decision; Part 4 a "
        "discussion of five minutes on issues raised in Part 3. Fluent, precise, and idiomatic; "
        "expect developed arguments, hedging, and evaluation.",
        {
            "Questions about you": ExamTask(
                "Part 1",
                "Let's begin. What do you find most rewarding about your studies or your work, and why?",
                seconds=120,
            ),
            "Describing a scene": ExamTask(
                "Part 2",
                "Here are your pictures. They show people making difficult decisions. Choose two, and say "
                "what pressures they might be under and how they might be feeling.",
                seconds=60,
                card=Card(
                    "scene",
                    (
                        "Picture 1: a doctor in an emergency room, studying a patient's X-ray",
                        "Picture 2: a football referee surrounded by angry players",
                        "Picture 3: a judge in a courtroom, about to give a verdict",
                    ),
                ),
            ),
            "Negotiating a decision": ExamTask(
                "Part 3",
                "Here are some things that can affect how happy people are at work, and a question. Talk "
                "about how much each matters, and then we'll decide which matters most.",
                seconds=180,
                card=Card(
                    "points",
                    (
                        "How much do these matter for people's happiness at work?",
                        "salary",
                        "colleagues",
                        "flexible hours",
                        "a sense of purpose",
                        "opportunities to learn",
                    ),
                ),
            ),
            "Discussing a question": ExamTask(
                "Part 4",
                "Some argue that job satisfaction matters more than salary. Is that a luxury only some people"
                " can afford?",
                seconds=300,
            ),
        },
    ),
    "C2": SpeakingLevel(
        "Cambridge English C2 Proficiency",
        "As in the speaking test of C2 Proficiency, in pairs with two examiners: Part 1 an interview "
        "of two minutes, giving information and expressing or speculating about opinions; Part 2 a "
        "collaborative task of four minutes, reacting to pictures for a minute, then exchanging and "
        "justifying ideas and negotiating a decision; Part 3 a long turn of about two minutes on a "
        "card with a question and some ideas, followed by a discussion of about six minutes led by "
        "the examiner. Speak as an educated native speaker, with idiom, nuance, and a challenging "
        "line of argument.",
        {
            "Questions about you": ExamTask(
                "Part 1",
                "To start with, how do you think the place where you grew up has shaped the person you are?",
                seconds=120,
            ),
            "Negotiating a decision": ExamTask(
                "Part 2",
                "A museum is planning an exhibition on how technology has changed our lives. Look at the "
                "possible themes on your card. Discuss which are most significant, and agree on the two the "
                "exhibition should focus on.",
                seconds=240,
                card=Card(
                    "scene",
                    (
                        "Picture 1: a family at dinner, each person looking at a phone",
                        "Picture 2: a surgeon operating with a robotic arm",
                        "Picture 3: a farmer checking crops with a drone",
                        "Picture 4: an elderly woman on a video call with her grandchildren",
                        "Picture 5: an empty office with rows of computers",
                    ),
                ),
            ),
            "Giving a short talk": ExamTask(
                "Part 3",
                "Here is your card. Please talk about the question for about two minutes.",
                seconds=120,
                card=Card(
                    "points",
                    (
                        "Is it ever right to keep the truth from people for their own good?",
                        "medicine",
                        "politics",
                        "family life",
                    ),
                ),
            ),
            "Discussing a question": ExamTask(
                "Part 3",
                "Do you think public trust in experts has declined, and if so, what might restore it?",
                seconds=360,
            ),
        },
    ),
}

OPENERS = {
    "Questions about you": "Good morning. First, I'd like to know something about you. Where are you from, and what do you do?",
    "Asking and answering on a theme": "Our theme is food. I'll start: what do you usually have for breakfast? Then you ask me a question.",
    "Making requests": "We're in an office. I'll say a word, and you ask me for something with it. The first word is \"pen\".",
    "Telling about your life": "Tell me a little about your home, please. Where do you live, and what do you like about it?",
    "Describing a scene": "In this photo, a family is having a picnic in a park. Can you tell me what the people are doing and how they feel?",
    "Planning something together": "Our friend Anna has her birthday next week. Shall we plan a small party for her? When are you free?",
    "A role play": "You're in a clothes shop and want to change a jacket. I'm the shop assistant. Hello, how can I help you?",
    "Quick replies": "I'll say a line, and you answer straight away. Let's start: excuse me, is this seat free?",
    "Giving a short talk": "Your topic is sport at school. Talk about your own experience, how it is in your country, and what you think of it. Please begin.",
    "Discussing a question": "Today's question: should cars be banned from city centres? What do you think?",
    "Explaining data": "A survey found that 60 percent of young people get their news only online, and just 10 percent from newspapers. What do these figures tell you?",
    "Talking about a text": "A short article says more and more companies are trying a four-day week. Staff are happier, but some customers complain. What are the main points for you?",
    "Negotiating a decision": "Our town has money for one new project: a park, a library, or more cycle lanes. We have to choose one. What would you suggest?",
}
