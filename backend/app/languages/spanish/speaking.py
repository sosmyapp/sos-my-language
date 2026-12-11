"""How the speaking part (Expresión e interacción orales) of the DELE goes at each level, and the
first line of each task of it as a built-in topic.

Taken from the Instituto Cervantes' specifications of the DELE A1 to C2 (especificaciones, 2018)
and its model papers of B1, C1, and C2. The tasks (tareas) are numbered as the exam numbers them, so that the tutor, and later a
mock exam, holds them as they are.
"""

from ..base import Card, ExamTask, SpeakingLevel

SPEAKING_LEVELS = {
    "A1": SpeakingLevel(
        "DELE A1",
        "As in the speaking part of the DELE A1, with the interviewer: Tarea 1 a short prepared "
        "monologue giving one's personal details (name, age, nationality, languages, work), Tarea 2 a"
        " short monologue on one's immediate surroundings (daily life, people one knows, places), "
        "Tarea 3 a conversation with the interviewer about what was said, in which the candidate also"
        " asks the interviewer two questions. Speak slowly, in very short sentences with the most "
        "common words; one simple question at a time.",
        {
            "Telling about your life": ExamTask(
                "Tareas 1–2",
                "Hola. Preséntese, por favor: ¿cómo se llama, cuántos años tiene y de dónde es? Después "
                "hábleme de su familia.",
            ),
            "Questions about you": ExamTask(
                "Tarea 3",
                "Muy bien. Ahora unas preguntas: ¿qué hace usted los fines de semana? Y luego usted me hace "
                "dos preguntas a mí.",
            ),
        },
    ),
    "A2": SpeakingLevel(
        "DELE A2",
        "As in the speaking part of the DELE A2, with the examiner: Tarea 1 a short monologue of two "
        "to three minutes on experiences of one's daily life, on one of two themes, Tarea 2 a "
        "monologue describing a photograph of an everyday scene (shopping, transport), Tarea 3 a "
        "conversation in a simulated situation drawn from that photograph, to get what one needs. "
        "Short, simple sentences in the present, the pretérito perfecto and indefinido, and ir a; "
        "everyday words.",
        {
            "Telling about your life": ExamTask(
                "Tarea 1",
                "Hábleme de su barrio, por favor: dónde vive, qué hay cerca de su casa y qué hace allí "
                "normalmente.",
                seconds=180,
            ),
            "Describing a scene": ExamTask(
                "Tarea 2",
                "Mire la foto de su tarjeta y descríbala, por favor: ¿dónde está la gente, qué hace y qué "
                "compra?",
                card=Card(
                    "scene",
                    (
                        "A busy fruit market in the morning",
                        "A woman is choosing oranges",
                        "The seller is weighing apples",
                        "There are baskets of strawberries and bananas",
                        "A child is holding the woman's bag",
                    ),
                ),
            ),
            "A role play": ExamTask(
                "Tarea 3",
                "Usted está en una estación y quiere comprar un billete de tren a Sevilla. Yo trabajo en la "
                "taquilla. Buenos días, ¿qué desea?",
            ),
        },
    ),
    "B1": SpeakingLevel(
        "DELE B1",
        "As in the speaking part of the DELE B1, with the interviewer: Tarea 1 a short rehearsed "
        "presentation of two to three minutes giving one's opinion, experiences, or wishes about a "
        "theme or a headline, Tarea 2 a conversation on that theme, Tarea 3 describing a photograph "
        "and answering questions on it, Tarea 4 a simulated everyday situation drawn from the "
        "photograph (changing or returning something, a complaint, an appointment). Connected "
        "sentences with reasons and examples, past tenses, and the subjunctive of wishes and advice.",
        {
            "Giving a short talk": ExamTask(
                "Tarea 1",
                "Su tema es «Las vacaciones ideales». Hable de cómo le gusta pasar las vacaciones, de un "
                "viaje que recuerde y de por qué. Puede empezar.",
                seconds=180,
            ),
            "Discussing a question": ExamTask(
                "Tarea 2",
                "Ha dicho que prefiere viajar solo. ¿No cree que se disfruta más un viaje en compañía? ¿Por "
                "qué?",
            ),
            "Describing a scene": ExamTask(
                "Tarea 3",
                "Mire la foto de su tarjeta. Describa a las personas, dónde están y qué cree que celebran.",
                card=Card(
                    "scene",
                    (
                        "A small kitchen in the evening",
                        "Four young people are cooking dinner together",
                        "One is cutting tomatoes, another is opening a bottle",
                        "There are balloons and a big sign on the wall",
                        "Everyone is laughing",
                    ),
                ),
            ),
            "A role play": ExamTask(
                "Tarea 4",
                "Usted compró un abrigo en nuestra tienda y tiene un problema con la cremallera. Yo soy el "
                "dependiente. Buenas tardes, ¿en qué le puedo ayudar?",
            ),
        },
    ),
    "B2": SpeakingLevel(
        "DELE B2",
        "As in the speaking part of the DELE B2, with the interviewer: Tarea 1 weighing the pros and "
        "cons of five to seven proposals for solving a problem, then a conversation about one's views"
        " on it, Tarea 2 a short monologue on a situation from a photograph and a conversation about "
        "one's experiences and opinions on it, Tarea 3 an informal conversation on the results of an "
        "opinion survey or a news item about a trend. Natural speech at normal pace, with arguments, "
        "concessions, hypotheses, and precise words.",
        {
            "Negotiating a decision": ExamTask(
                "Tarea 1",
                "En muchas ciudades los jóvenes no encuentran vivienda. En su tarjeta hay varias propuestas. "
                "¿Qué ventajas e inconvenientes ve en cada una?",
                card=Card(
                    "points",
                    (
                        "Los jóvenes no encuentran vivienda. Propuestas:",
                        "Construir más pisos de alquiler público.",
                        "Dar ayudas directas a los jóvenes para el alquiler.",
                        "Limitar los pisos turísticos en el centro.",
                        "Ofrecer viviendas compartidas con personas mayores.",
                        "Bajar los impuestos a quien alquile a jóvenes.",
                    ),
                ),
            ),
            "Describing a scene": ExamTask(
                "Tarea 2",
                "Mire la foto de su tarjeta. Imagine la situación: ¿qué ha pasado y cómo se sienten? ¿Le ha "
                "pasado algo así a usted?",
                card=Card(
                    "scene",
                    (
                        "A noisy open-plan office",
                        "Phones are ringing and people are talking loudly",
                        "A young woman covers her ears and stares at her screen",
                        "Two colleagues argue next to a printer that is not working",
                    ),
                ),
            ),
            "Explaining data": ExamTask(
                "Tarea 3",
                "Mire los resultados de esta encuesta imaginaria en una gran empresa. ¿Qué le parecen estos "
                "datos?",
                card=Card(
                    "data",
                    (
                        "Encuesta imaginaria en una gran empresa",
                        "Teletrabaja al menos un día a la semana | 45 %",
                        "No quiere volver a la oficina todos los días | 70 %",
                        "Dice que trabaja más horas desde casa | 38 %",
                    ),
                ),
            ),
        },
    ),
    "C1": SpeakingLevel(
        "DELE C1",
        "As in the speaking part of the DELE C1, with the interviewer: Tarea 1 a monologue of three "
        "to five minutes summing up and assessing a long text read in the preparation, Tarea 2 a "
        "conversation on it, arguing a position and answering complex questions and counterarguments "
        "fluently, Tarea 3 a conversation to reach an agreement with the interviewer, choosing among "
        "options shown in photographs, posters, or slogans. Fluent, precise, and idiomatic; press the"
        " learner to go deeper.",
        {
            "Talking about a text": ExamTask(
                "Tarea 1",
                "Lea el texto de su tarjeta. Resuma sus ideas principales y valórelas, por favor.",
                seconds=300,
                card=Card(
                    "text",
                    (
                        "La inteligencia artificial ya forma parte de la vida universitaria. Muchos estudiantes la "
                        "usan para resumir lecturas, corregir sus textos o preparar exámenes.",
                        "Sus defensores dicen que permite aprender de forma más personalizada y dedicar más tiempo a "
                        "pensar. Sus críticos temen que los estudiantes dejen de esforzarse y que los trabajos "
                        "escritos pierdan su valor.",
                        "Algunas universidades ya han cambiado la forma de evaluar: más exámenes orales y más "
                        "proyectos en clase.",
                    ),
                ),
            ),
            "Discussing a question": ExamTask(
                "Tarea 2",
                "Usted dice que la inteligencia artificial puede ayudar a los estudiantes. Pero ¿no corremos "
                "el riesgo de que dejen de pensar por sí mismos?",
            ),
            "Negotiating a decision": ExamTask(
                "Tarea 3",
                "El ayuntamiento quiere lanzar una campaña para que la gente lea más. En su tarjeta hay tres "
                "carteles posibles. Tenemos que elegir uno juntos. ¿Cuál le convence más y por qué?",
                card=Card(
                    "points",
                    (
                        "Campaña para fomentar la lectura",
                        "Cartel 1: «Un libro, mil viajes»",
                        "Cartel 2: «Apaga la pantalla, enciende la imaginación»",
                        "Cartel 3: «Quince minutos al día cambian tu vida»",
                    ),
                ),
            ),
        },
    ),
    "C2": SpeakingLevel(
        "DELE C2",
        "As in the speaking part of the DELE C2, with the interviewer: Tarea 1 a monologue of six to "
        "eight minutes drawing together information from two or three texts and a graphic on one "
        "theme, in the register of an exam, Tarea 2 a conversation on it, answering arguments and "
        "requests for clarification, Tarea 3 an improvised, informal exchange of opinions on four or "
        "five press headlines about one theme. Speak as an educated native speaker, with idiom, "
        "nuance, and a challenging line of argument.",
        {
            "Talking about a text": ExamTask(
                "Tarea 1",
                "Los textos y el gráfico de su tarjeta tratan de la despoblación de las zonas rurales. "
                "Exponga lo que dicen y cómo se relacionan entre sí.",
                seconds=480,
                card=Card(
                    "text",
                    (
                        "Texto 1: Muchos pueblos pierden población cada año, porque los jóvenes se van a estudiar y a"
                        " trabajar a la ciudad y no vuelven.",
                        "Texto 2: Algunos pueblos atraen a nuevos vecinos con el teletrabajo, viviendas baratas y una"
                        " buena conexión a internet.",
                        "Gráfico (datos imaginarios): población rural del país, 1990: 30 %; 2020: 18 %.",
                    ),
                ),
            ),
            "Discussing a question": ExamTask(
                "Tarea 3",
                "Mire los titulares de su tarjeta sobre la semana laboral de cuatro días. ¿Qué opina usted?",
                card=Card(
                    "points",
                    (
                        "Titulares sobre la semana laboral de cuatro días",
                        "«Más productividad y menos estrés»",
                        "«Las pymes no pueden permitírselo»",
                        "«Un experimento que divide a los trabajadores»",
                        "«¿El fin del viernes laborable?»",
                    ),
                ),
            ),
        },
    ),
}

OPENERS = {
    "Questions about you": "Buenos días. Primero, unas preguntas sobre usted. ¿Cómo se llama y de dónde es?",
    "Asking and answering on a theme": "Nuestro tema es la comida. Empiezo yo: ¿qué desayuna normalmente? Después me pregunta usted.",
    "Making requests": "Estamos en una oficina. Yo digo una palabra y usted me pide algo con ella. La primera palabra es «bolígrafo».",
    "Telling about your life": "Hábleme un poco de su casa, por favor. ¿Dónde vive y qué le gusta de ella?",
    "Describing a scene": "En la foto hay una familia haciendo un pícnic en un parque. ¿Puede describir qué hacen las personas y cómo se sienten?",
    "Planning something together": "Nuestra amiga Ana cumple años la semana que viene. ¿Organizamos una pequeña fiesta? ¿Cuándo tienes tiempo?",
    "A role play": "Usted está en una tienda de ropa y quiere cambiar una chaqueta. Yo soy el dependiente. Buenos días, ¿en qué puedo ayudarle?",
    "Quick replies": "Yo digo una frase y usted contesta enseguida. Empezamos: perdone, ¿está libre este asiento?",
    "Giving a short talk": "Su tema es el deporte en la escuela. Hable de su experiencia, de cómo es en su país y de lo que opina. Puede empezar.",
    "Discussing a question": "La pregunta de hoy: ¿habría que prohibir los coches en el centro de las ciudades? ¿Qué opina usted?",
    "Explaining data": "Una encuesta dice que el 60 % de los jóvenes lee las noticias solo en internet y solo el 10 % en el periódico. ¿Qué le dicen estos datos?",
    "Talking about a text": "Un texto breve dice que cada vez más empresas prueban la semana de cuatro días. Los empleados están más contentos, pero algunos clientes se quejan. ¿Cuáles son para usted las ideas principales?",
    "Negotiating a decision": "Nuestra ciudad tiene dinero para un proyecto: un parque, una biblioteca o más carriles bici. Tenemos que elegir uno. ¿Qué propone?",
}
