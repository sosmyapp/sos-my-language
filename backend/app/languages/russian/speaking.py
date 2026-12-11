"""How the speaking part (субтест «Говорение») of the ТРКИ goes at each level, and the first line
of each task of it as a built-in topic.

Taken from the typical tests (типовые тесты) and demo versions of the ТЭУ (A1), ТБУ (A2), and
ТРКИ-1 to ТРКИ-4 (B1 to C2). The tasks (задания) are numbered as the exam numbers them, so that the
tutor, and later a mock exam, holds them as they are.
"""

from ..base import SpeakingLevel

SPEAKING_LEVELS = {
    "A1": SpeakingLevel(
        "As in the speaking part of the ТЭУ (A1): задание 1 replying to the examiner's lines in short "
        "everyday exchanges, задание 2 starting a dialogue in a given situation (asking the way, "
        "buying something), задание 3 a short story about oneself (name, family, work or study, "
        "free time). Speak slowly, in very short sentences with the most common words; one simple "
        "question at a time.",
        ("Quick replies", "A role play", "Telling about your life"),
    ),
    "A2": SpeakingLevel(
        "As in the speaking part of the ТБУ (A2): задание 1 replying to lines in everyday "
        "exchanges, задание 2 starting dialogues in everyday situations, задание 3 retelling a short "
        "text read and answering questions on it, задание 4 a story about oneself on a theme. Short, "
        "simple sentences with the past and future tenses and verbs of motion; everyday words.",
        ("Quick replies", "A role play", "Talking about a text", "Telling about your life"),
    ),
    "B1": SpeakingLevel(
        "As in the speaking part of the ТРКИ-1 (B1): задание 1 replying to lines in dialogues, "
        "задание 2 starting dialogues in situations (a hotel, a ticket office, a doctor), задание 3 "
        "retelling a text and giving one's view of it, задание 4 a monologue on a theme of about "
        "twenty sentences (one's city, studies, friends). Connected sentences with reasons and "
        "examples, aspect pairs and participles of daily use.",
        ("Quick replies", "A role play", "Talking about a text", "Giving a short talk"),
    ),
    "B2": SpeakingLevel(
        "As in the speaking part of the ТРКИ-2 (B2): задание 1 replying to lines in dialogues on "
        "social themes, задание 2 role plays from a video clip or a situation, задание 3 retelling "
        "and assessing a text, задание 4 a discussion defending a position on a problem. Natural "
        "speech at normal pace, with arguments, concessions, and precise words.",
        ("Quick replies", "A role play", "Talking about a text", "Discussing a question"),
    ),
    "C1": SpeakingLevel(
        "As in the speaking part of the ТРКИ-3 (C1): задание 1 replying to lines that need a precise, "
        "fitting reaction, задание 2 role plays in official and public situations, задание 3 "
        "presenting and assessing a text on a social theme, задание 4 a discussion persuading the "
        "partner. Fluent, precise, and idiomatic; press the learner to argue at length.",
        ("Quick replies", "A role play", "Talking about a text", "Discussing a question"),
    ),
    "C2": SpeakingLevel(
        "As in the speaking part of the ТРКИ-4 (C2): role plays in professional and public "
        "situations, presenting and assessing texts, and a debate in which the learner persuades, "
        "refutes, and negotiates an outcome. Speak as an educated native speaker, with idiom, "
        "register, and nuance; challenge the learner's arguments.",
        ("A role play", "Talking about a text", "Discussing a question", "Negotiating a decision"),
    ),
}

OPENERS = {
    "Questions about you": "Здравствуйте! Сначала несколько вопросов о вас. Как вас зовут и откуда вы?",
    "Asking and answering on a theme": "Наша тема — еда. Я начну: что вы обычно едите на завтрак? Потом вы спросите меня.",
    "Making requests": "Мы в офисе. Я говорю слово, а вы о чём-то меня просите. Первое слово — «ручка».",
    "Telling about your life": "Расскажите, пожалуйста, немного о вашей квартире. Где вы живёте и что вам там нравится?",
    "Describing a picture": "На фотографии семья отдыхает в парке на пикнике. Опишите, пожалуйста, что делают люди и как они себя чувствуют.",
    "Planning something together": "У нашей подруги Анны на следующей неделе день рождения. Давай устроим небольшой праздник? Когда ты свободен?",
    "A role play": "Вы в магазине одежды и хотите обменять куртку. Я продавец. Здравствуйте, чем могу помочь?",
    "Quick replies": "Я говорю фразу, а вы сразу отвечаете. Начнём: извините, это место свободно?",
    "Giving a short talk": "Ваша тема — спорт в школе. Расскажите о своём опыте, о том, как это в вашей стране, и что вы об этом думаете. Начинайте, пожалуйста.",
    "Discussing a question": "Сегодняшний вопрос: нужно ли запретить машины в центре города? Что вы думаете?",
    "Explaining data": "Опрос показал: 60 процентов молодых людей читают новости только в интернете и только 10 процентов — в газетах. О чём говорят эти цифры?",
    "Talking about a text": "В коротком тексте говорится, что всё больше компаний переходят на четырёхдневную неделю. Сотрудники довольны, но некоторые клиенты жалуются. Что для вас главное в этом тексте?",
    "Negotiating a decision": "У нашего города есть деньги на один проект: парк, библиотеку или велодорожки. Нужно выбрать один. Что вы предлагаете?",
}
