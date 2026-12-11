"""How the speaking part of the Cambridge English exams goes at each level, and the first line of
each task of it as a built-in topic.

Taken from Cambridge English's own exam format pages (cambridgeenglish.org, read in December 2026)
of A1 Movers, A2 Key, B1 Preliminary, B2 First, C1 Advanced, and C2 Proficiency. The parts are numbered as the exam numbers them, so
that the tutor, and later a mock exam, holds them as they are.
"""

from ..base import ExamTask, SpeakingLevel

SPEAKING_LEVELS = {
    "A1": SpeakingLevel(
        "As in the speaking test of Cambridge English A1 Movers, alone with the examiner: Part 1 name "
        "and age, then four differences between two similar pictures, Part 2 telling a picture story "
        "from four pictures after the examiner starts it, Part 3 picking the odd one out of four "
        "pictures and saying why, Part 4 personal questions about school, weekends, friends, and "
        "hobbies. Speak slowly, in very short sentences with the most common words; one simple "
        "question at a time, and accept short answers.",
        {
            "Questions about you": ExamTask("Hello! What's your name, and how old are you? Tell me about your school."),
            "Describing a picture": ExamTask("Look at this picture: a park with a boy on a bike and a dog. In my picture the bike is red. What colour is the bike in your picture?"),
        },
    ),
    "A2": SpeakingLevel(
        "As in the speaking test of A2 Key, in pairs with two examiners: Part 1 an interview of three "
        "to four minutes, answering questions with factual or personal information; Part 2 a "
        "discussion of five to six minutes about likes and dislikes, giving reasons. Short, simple "
        "sentences in the present, past, and going to; everyday words of home, school, free time, "
        "and travel.",
        {
            "Questions about you": ExamTask("Good morning. What's your name? Where do you live, and who do you live with?"),
            "Asking and answering on a theme": ExamTask("Let's talk about weekend activities: going to the cinema, playing sports, or shopping. Which do you like best, and why?"),
        },
    ),
    "B1": SpeakingLevel(
        "As in the speaking test of B1 Preliminary, in pairs with two examiners: Part 1 an interview "
        "of two minutes giving factual or personal information; Part 2 an extended turn, describing a "
        "colour photograph for about a minute; Part 3 a discussion of four minutes, making and "
        "responding to suggestions, discussing alternatives, and negotiating agreement; Part 4 a "
        "general conversation on likes, dislikes, experiences, opinions, and habits. Connected "
        "sentences with reasons and examples.",
        {
            "Questions about you": ExamTask("Hello. Can you tell me what you do in your free time, and how long you've been doing it?"),
            "Describing a picture": ExamTask("Here's a photo of a family cooking together in a kitchen. Please tell me what you can see in it."),
            "Negotiating a decision": ExamTask("A young man wants to get fitter, but he's very busy. Here are some ideas: cycling to work, joining a gym, or walking at lunchtime. Which do you think is best for him?"),
            "Discussing a question": ExamTask("Do you think people do enough exercise these days? Why or why not?"),
        },
    ),
    "B2": SpeakingLevel(
        "As in the speaking test of B2 First, in pairs with two examiners: Part 1 an interview of two "
        "minutes on past experiences, present circumstances, and future plans; Part 2 a long turn, "
        "comparing two photographs for one minute without interruption and answering the question "
        "printed with them; Part 3 a collaborative task, discussing a question with written prompts "
        "for two minutes, then making a decision together in one minute; Part 4 a discussion of four "
        "minutes on the topic of Part 3. Natural speech at normal pace, speculating, comparing, "
        "and justifying.",
        {
            "Questions about you": ExamTask("First, I'd like to know a bit about you. What are you planning to do in the next few years?"),
            "Describing a picture": ExamTask("Here are two photos: people studying alone in a library, and a group studying together in a café. Compare them, and say which way of studying is more effective."),
            "Negotiating a decision": ExamTask("Your town wants young people to spend more time outdoors. Talk about these ideas: a skate park, free sports classes, a music festival, an outdoor cinema, and community gardens. Then decide which would attract most young people."),
            "Discussing a question": ExamTask("Some people say young people spend too much time indoors these days. How far do you agree?"),
        },
    ),
    "C1": SpeakingLevel(
        "As in the speaking test of C1 Advanced, in pairs with two examiners: Part 1 an interview of "
        "two minutes on interests, studies, or career; Part 2 a long turn, talking about two of three "
        "pictures for one uninterrupted minute, comparing and speculating, with the partner "
        "commenting for about thirty seconds; Part 3 a collaborative task, discussing written "
        "prompts for about two minutes, then answering a further question that needs a decision; "
        "Part 4 a discussion of five minutes on issues raised in Part 3. Fluent, precise, and "
        "idiomatic; expect developed arguments, hedging, and evaluation.",
        {
            "Questions about you": ExamTask("Let's begin. What do you find most rewarding about your studies or your work, and why?"),
            "Describing a picture": ExamTask("These pictures show people making difficult decisions: a doctor, a referee, and a judge. Choose two, and say what pressures they might be under and how they might be feeling."),
            "Negotiating a decision": ExamTask("Here are some factors that affect how happy people are at work: salary, colleagues, flexible hours, a sense of purpose, and opportunities to learn. Talk about how much each matters, then decide which matters most."),
            "Discussing a question": ExamTask("Some argue that job satisfaction matters more than salary. Is that a luxury only some people can afford?"),
        },
    ),
    "C2": SpeakingLevel(
        "As in the speaking test of C2 Proficiency, in pairs with two examiners: Part 1 an interview "
        "of two minutes, giving information and expressing or speculating about opinions; Part 2 a "
        "collaborative task of four minutes, reacting to pictures for a minute, then exchanging and "
        "justifying ideas and negotiating a decision; Part 3 a long turn of about two minutes on a "
        "card with a question and some ideas, followed by a discussion of about six minutes led by "
        "the examiner. Speak as an educated native speaker, with idiom, nuance, and a challenging "
        "line of argument.",
        {
            "Questions about you": ExamTask("To start with, how do you think the place where you grew up has shaped the person you are?"),
            "Negotiating a decision": ExamTask("A museum is planning an exhibition on how technology has changed our lives, and these pictures are possible themes. Discuss which aspects are most significant, and agree on the two the exhibition should focus on."),
            "Giving a short talk": ExamTask("Here is your question: is it ever right to keep the truth from people for their own good? You might consider medicine, politics, and family life. Please talk for about two minutes."),
            "Discussing a question": ExamTask("Do you think public trust in experts has declined, and if so, what might restore it?"),
        },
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
