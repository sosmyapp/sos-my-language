"""How the speaking part (субтест «Говорение») of the ТРКИ goes at each level, and the first line
of each task of it as a built-in topic.

Taken from the demo versions and typical tests (типовые тесты) of the ТЭУ (A1), ТБУ (A2), ТРКИ-1
(B1), ТРКИ-2 (B2), ТРКИ-3 (C1), and ТРКИ-4 (C2), subtest «Говорение». The tasks (задания) are numbered as the exam numbers them, so that the
tutor, and later a mock exam, holds them as they are.
"""

from ..base import ExamTask, SpeakingLevel

SPEAKING_LEVELS = {
    "A1": SpeakingLevel(
        "As in the speaking subtest of the ТЭУ (A1), with the examiner: задание 1 replying to the "
        "examiner's lines in five short everyday exchanges, задание 2 starting a dialogue in five "
        "described situations, задание 3 a story about how one spends one's free time. Without "
        "preparation, except for the story. Speak slowly, in very short sentences with the most "
        "common words; one simple line at a time.",
        {
            "Quick replies": ExamTask("Я говорю фразу, а вы отвечаете. Начнём: здравствуйте! Как вас зовут?"),
            "A role play": ExamTask("Вы в магазине и хотите купить хлеб и молоко. Начните разговор с продавцом."),
            "Telling about your life": ExamTask("Расскажите, пожалуйста, как вы проводите свободное время: что вы делаете и куда ходите?"),
        },
    ),
    "A2": SpeakingLevel(
        "As in the speaking subtest of the ТБУ (A2), with the examiner: задания 1–2 replying to lines in "
        "everyday exchanges, задание 3 starting dialogues in five described situations, задание 4 "
        "reading a short story and saying what problem interested its author, задание 5 telling a "
        "journalist what one usually does in the holidays. Short, simple sentences with the past and "
        "future tenses and verbs of motion; everyday words.",
        {
            "Quick replies": ExamTask("Я говорю фразу, а вы сразу отвечаете. Начнём: вы были вчера в магазине. Что вы там купили?"),
            "A role play": ExamTask("Вы хотите пойти в театр в субботу. Позвоните в кассу и узнайте, есть ли билеты."),
            "Talking about a text": ExamTask("В рассказе, который вы прочитали, молодой человек долго не может выбрать профессию. Какая проблема интересовала автора?"),
            "Telling about your life": ExamTask("Я журналист и пишу о том, как отдыхает молодёжь. Расскажите, что вы обычно делаете на каникулах."),
        },
    ),
    "B1": SpeakingLevel(
        "As in the speaking subtest of the ТРКИ-1 (B1), with the examiner: задание 1 replying to lines "
        "in five dialogues, задание 2 starting dialogues in five described situations, задание 3 "
        "retelling briefly a story read and giving one's view of it, задание 4 telling new "
        "acquaintances about one's studies or work, interests, and free time. Connected sentences "
        "with reasons and examples, aspect pairs, and participles of daily use.",
        {
            "Quick replies": ExamTask("Отвечайте на мои реплики. Первая: доктор, я плохо себя чувствую, у меня болит голова."),
            "A role play": ExamTask("Вы приехали в гостиницу, но вашего бронирования нет. Начните разговор с администратором."),
            "Talking about a text": ExamTask("Вы прочитали рассказ художника о его встрече с композитором Чайковским. Кратко перескажите его и скажите, что вы о нём думаете."),
            "Telling about your life": ExamTask("Мы с друзьями рассказали вам о наших увлечениях. Теперь расскажите вы: где вы учитесь или работаете и чем интересуетесь?"),
        },
    ),
    "B2": SpeakingLevel(
        "As in the speaking subtest of the ТРКИ-2 (B2), with the examiner: задания 1–12 reacting to "
        "lines with a given intention (disagreeing with antonyms, reacting and explaining, saying a "
        "line with the intonation of an intention), задание 13 telling friends about a video clip "
        "seen: the situation, the people, and why it came about, задание 14 a dialogue arising from a "
        "newspaper announcement (applying for an internship abroad), задание 15 a discussion of a "
        "problem chosen by the examiner. Natural speech at normal pace, with arguments, "
        "concessions, and precise words.",
        {
            "Quick replies": ExamTask("Мы с вами на автобусной экскурсии. Мне она очень понравилась, а вам нет. Возразите мне: экскурсия была интересная!"),
            "Describing a picture": ExamTask("Вы только что посмотрели короткий фильм: молодая семья ссорится из-за переезда в другой город. Расскажите друзьям, что произошло и почему."),
            "A role play": ExamTask("Вы прочитали объявление о конкурсе на стажировку в зарубежном университете. Позвоните в комиссию и узнайте условия участия."),
            "Discussing a question": ExamTask("Давайте обсудим проблему: нужно ли студентам работать во время учёбы? Какова ваша позиция?"),
        },
    ),
    "C1": SpeakingLevel(
        "As in the speaking subtest of the ТРКИ-3 (C1), with the examiner: задания 1–12 reacting "
        "precisely to lines with a given intention (agreeing in other words, objecting and "
        "persuading, intonation), задание 13 a reasoned monologue on a moral or ethical theme, "
        "drawing on a video clip, задание 14 a role play in an official situation (a head of a "
        "school answering an official letter), задание 15 a discussion of a socially important "
        "problem. Fluent, precise, and idiomatic; press the learner to argue at length.",
        {
            "Quick replies": ExamTask("Мой друг купил путёвку в Марокко и теперь жалеет. Я скажу его словами, а вы возразите и убедите его: «Зря я туда еду»."),
            "Giving a short talk": ExamTask("Мы обсуждаем вопрос «Поведение людей в экстремальной ситуации». Выскажите свою точку зрения и приведите примеры."),
            "A role play": ExamTask("Вы директор школы и получили письмо из отдела образования: нужно сократить часы спорта. Позвоните в отдел и обсудите это решение."),
            "Discussing a question": ExamTask("Обсудим социально значимую проблему: должно ли государство ограничивать время детей в интернете?"),
        },
    ),
    "C2": SpeakingLevel(
        "As in the speaking subtest of the ТРКИ-4 (C2), with the examiner: задания 1–4 objecting to "
        "lines with exactly chosen words, задания 5–8 insisting on one's rights in a public "
        "situation (a passenger on a cold train), задание 9 explaining a concept (responsibility, "
        "conscience) to listeners of different ages, задание 10 a head of a firm putting right a "
        "subordinate's programme, задание 11 a live radio talk for a public organisation. Speak as "
        "an educated native speaker, with idiom, register, and nuance; challenge the learner.",
        {
            "Quick replies": ExamTask("Возразите мне, используя антонимы к слову «мягкий». Первая реплика: у нашего директора очень мягкий характер."),
            "A role play": ExamTask("Вы пассажир поезда. Осень, в вагоне холодно, отопление не включают и одеяла не дают. Добейтесь от проводника соблюдения правил."),
            "Giving a short talk": ExamTask("Вам предоставили прямой эфир на радио от вашего клуба. Тема: «Молодёжь за здоровый образ жизни». Начинайте."),
        },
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
