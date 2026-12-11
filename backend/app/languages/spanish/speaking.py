"""How the speaking part (Expresión e interacción orales) of the DELE goes at each level, and the
first line of each task of it as a built-in topic.

Taken from the Instituto Cervantes' specifications of the DELE A1 to C2 (especificaciones, 2018)
and its model papers of B1, C1, and C2. The tasks (tareas) are numbered as the exam numbers them, so that the tutor, and later a
mock exam, holds them as they are.
"""

from ..base import ExamTask, SpeakingLevel

SPEAKING_LEVELS = {
    "A1": SpeakingLevel(
        "As in the speaking part of the DELE A1, with the interviewer: Tarea 1 a short prepared "
        "monologue giving one's personal details (name, age, nationality, languages, work), Tarea 2 a "
        "short monologue on one's immediate surroundings (daily life, people one knows, places), "
        "Tarea 3 a conversation with the interviewer about what was said, in which the candidate also "
        "asks the interviewer two questions. Speak slowly, in very short sentences with the most "
        "common words; one simple question at a time.",
        {
            "Telling about your life": ExamTask("Hola. Preséntese, por favor: ¿cómo se llama, cuántos años tiene y de dónde es? Después hábleme de su familia."),
            "Questions about you": ExamTask("Muy bien. Ahora unas preguntas: ¿qué hace usted los fines de semana? Y luego usted me hace dos preguntas a mí."),
        },
    ),
    "A2": SpeakingLevel(
        "As in the speaking part of the DELE A2, with the examiner: Tarea 1 a short monologue of two to "
        "three minutes on experiences of one's daily life, on one of two themes, Tarea 2 a monologue "
        "describing a photograph of an everyday scene (shopping, transport), Tarea 3 a conversation in "
        "a simulated situation drawn from that photograph, to get what one needs. Short, simple "
        "sentences in the present, the pretérito perfecto and indefinido, and ir a; everyday words.",
        {
            "Telling about your life": ExamTask("Hábleme de su barrio, por favor: dónde vive, qué hay cerca de su casa y qué hace allí normalmente."),
            "Describing a picture": ExamTask("En la foto, una mujer está comprando fruta en un mercado. Describa la escena, por favor: ¿dónde está, qué hace y qué compra?"),
            "A role play": ExamTask("Usted está en una estación y quiere comprar un billete de tren a Sevilla. Yo trabajo en la taquilla. Buenos días, ¿qué desea?"),
        },
    ),
    "B1": SpeakingLevel(
        "As in the speaking part of the DELE B1, with the interviewer: Tarea 1 a short rehearsed "
        "presentation of two to three minutes giving one's opinion, experiences, or wishes about a "
        "theme or a headline, Tarea 2 a conversation on that theme, Tarea 3 describing a photograph and "
        "answering questions on it, Tarea 4 a simulated everyday situation drawn from the photograph "
        "(changing or returning something, a complaint, an appointment). Connected sentences with "
        "reasons and examples, past tenses, and the subjunctive of wishes and advice.",
        {
            "Giving a short talk": ExamTask("Su tema es «Las vacaciones ideales». Hable de cómo le gusta pasar las vacaciones, de un viaje que recuerde y de por qué. Puede empezar."),
            "Discussing a question": ExamTask("Ha dicho que prefiere viajar solo. ¿No cree que se disfruta más un viaje en compañía? ¿Por qué?"),
            "Describing a picture": ExamTask("En la foto, unos jóvenes están en una cocina preparando una cena. Describa a las personas, dónde están y qué cree que celebran."),
            "A role play": ExamTask("Usted compró un abrigo en nuestra tienda y tiene un problema con la cremallera. Yo soy el dependiente. Buenas tardes, ¿en qué le puedo ayudar?"),
        },
    ),
    "B2": SpeakingLevel(
        "As in the speaking part of the DELE B2, with the interviewer: Tarea 1 weighing the pros and "
        "cons of five to seven proposals for solving a problem, then a conversation about one's "
        "views on it, Tarea 2 a short monologue on a situation from a photograph and a conversation "
        "about one's experiences and opinions on it, Tarea 3 an informal conversation on the results "
        "of an opinion survey or a news item about a trend. Natural speech at normal pace, with "
        "arguments, concessions, hypotheses, and precise words.",
        {
            "Negotiating a decision": ExamTask("En muchas ciudades los jóvenes no encuentran vivienda. Se proponen alquileres públicos más baratos, ayudas a los jóvenes y limitar los pisos turísticos. ¿Qué ventajas e inconvenientes ve en cada propuesta?"),
            "Describing a picture": ExamTask("En la foto, varias personas trabajan juntas en una oficina con mucho ruido. Imagine la situación: ¿qué ha pasado y cómo se sienten? ¿Le ha pasado algo así a usted?"),
            "Explaining data": ExamTask("Imagine una encuesta en una gran empresa: el 45 % de los empleados teletrabaja al menos un día a la semana, y el 70 % no quiere volver a la oficina todos los días. ¿Qué le parecen estos datos?"),
        },
    ),
    "C1": SpeakingLevel(
        "As in the speaking part of the DELE C1, with the interviewer: Tarea 1 a monologue of three to "
        "five minutes summing up and assessing a long text read in the preparation, Tarea 2 a "
        "conversation on it, arguing a position and answering complex questions and counterarguments "
        "fluently, Tarea 3 a conversation to reach an agreement with the interviewer, choosing among "
        "options shown in photographs, posters, or slogans. Fluent, precise, and idiomatic; press "
        "the learner to go deeper.",
        {
            "Talking about a text": ExamTask("El texto que ha leído trata de si la inteligencia artificial cambiará la forma de aprender en la universidad. Resuma sus ideas principales y valórelas, por favor."),
            "Discussing a question": ExamTask("Usted dice que la inteligencia artificial puede ayudar a los estudiantes. Pero ¿no corremos el riesgo de que dejen de pensar por sí mismos?"),
            "Negotiating a decision": ExamTask("El ayuntamiento quiere lanzar una campaña para que la gente lea más, y hay tres carteles posibles. Tenemos que elegir uno juntos. ¿Cuál le convence más y por qué?"),
        },
    ),
    "C2": SpeakingLevel(
        "As in the speaking part of the DELE C2, with the interviewer: Tarea 1 a monologue of six to "
        "eight minutes drawing together information from two or three texts and a graphic on one "
        "theme, in the register of an exam, Tarea 2 a conversation on it, answering arguments and "
        "requests for clarification, Tarea 3 an improvised, informal exchange of opinions on four or "
        "five press headlines about one theme. Speak as an educated native speaker, with idiom, "
        "nuance, and a challenging line of argument.",
        {
            "Talking about a text": ExamTask("Los textos y el gráfico que ha preparado tratan de la despoblación de las zonas rurales. Exponga lo que dicen y cómo se relacionan entre sí."),
            "Discussing a question": ExamTask("Varios titulares de prensa hablan de la semana laboral de cuatro días: «Más productividad», «Las pymes no pueden permitírselo». ¿Qué opina usted?"),
        },
    ),
}

OPENERS = {
    "Questions about you": "Buenos días. Primero, unas preguntas sobre usted. ¿Cómo se llama y de dónde es?",
    "Asking and answering on a theme": "Nuestro tema es la comida. Empiezo yo: ¿qué desayuna normalmente? Después me pregunta usted.",
    "Making requests": "Estamos en una oficina. Yo digo una palabra y usted me pide algo con ella. La primera palabra es «bolígrafo».",
    "Telling about your life": "Hábleme un poco de su casa, por favor. ¿Dónde vive y qué le gusta de ella?",
    "Describing a picture": "En la foto hay una familia haciendo un pícnic en un parque. ¿Puede describir qué hacen las personas y cómo se sienten?",
    "Planning something together": "Nuestra amiga Ana cumple años la semana que viene. ¿Organizamos una pequeña fiesta? ¿Cuándo tienes tiempo?",
    "A role play": "Usted está en una tienda de ropa y quiere cambiar una chaqueta. Yo soy el dependiente. Buenos días, ¿en qué puedo ayudarle?",
    "Quick replies": "Yo digo una frase y usted contesta enseguida. Empezamos: perdone, ¿está libre este asiento?",
    "Giving a short talk": "Su tema es el deporte en la escuela. Hable de su experiencia, de cómo es en su país y de lo que opina. Puede empezar.",
    "Discussing a question": "La pregunta de hoy: ¿habría que prohibir los coches en el centro de las ciudades? ¿Qué opina usted?",
    "Explaining data": "Una encuesta dice que el 60 % de los jóvenes lee las noticias solo en internet y solo el 10 % en el periódico. ¿Qué le dicen estos datos?",
    "Talking about a text": "Un texto breve dice que cada vez más empresas prueban la semana de cuatro días. Los empleados están más contentos, pero algunos clientes se quejan. ¿Cuáles son para usted las ideas principales?",
    "Negotiating a decision": "Nuestra ciudad tiene dinero para un proyecto: un parque, una biblioteca o más carriles bici. Tenemos que elegir uno. ¿Qué propone?",
}
