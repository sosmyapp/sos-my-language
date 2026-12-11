"""How the speaking part (Expresión e interacción orales) of the DELE goes at each level, and the
first line of each task of it as a built-in topic.

Taken from the Instituto Cervantes' specifications (especificaciones) and model papers of the DELE
A1 to C2. The tasks (tareas) are numbered as the exam numbers them, so that the tutor, and later a
mock exam, holds them as they are.
"""

from ..base import SpeakingLevel

SPEAKING_LEVELS = {
    "A1": SpeakingLevel(
        "As in the speaking part of the DELE A1: Tarea 1 a personal presentation (name, age, "
        "nationality, languages, work, address), Tarea 2 a short talk on an everyday theme (family, "
        "home, free time), Tarea 3 a conversation with the examiner on Tareas 1 and 2, Tarea 4 short "
        "dialogues from pictures, asking for and giving things in a shop or a café. Speak slowly, in "
        "very short sentences with the most common words; one simple question at a time.",
        ("Telling about your life", "Questions about you", "A role play"),
    ),
    "A2": SpeakingLevel(
        "As in the speaking part of the DELE A2: Tarea 1 a monologue of two to three minutes on an "
        "everyday theme, Tarea 2 describing a photograph, Tarea 3 a simulated conversation in an "
        "everyday situation (a shop, a travel agency, a restaurant). Short, simple sentences in the "
        "present, the pretérito perfecto and indefinido, and ir a; everyday words of home, work, "
        "shopping, and free time.",
        ("Telling about your life", "Describing a picture", "A role play"),
    ),
    "B1": SpeakingLevel(
        "As in the speaking part of the DELE B1: Tarea 1 a presentation of two to three minutes on a "
        "theme, from prompts, Tarea 2 a conversation with the examiner on it, Tarea 3 describing a "
        "photograph of an imagined situation and talking about it, Tarea 4 a simulated conversation "
        "to solve an everyday problem. Connected sentences with reasons and examples, past tenses "
        "and the subjunctive of wishes and advice; familiar topics of daily life and work.",
        ("Giving a short talk", "Discussing a question", "Describing a picture", "A role play"),
    ),
    "B2": SpeakingLevel(
        "As in the speaking part of the DELE B2: Tarea 1 weighing several proposals for solving a "
        "problem and discussing them with the examiner, Tarea 2 describing a photograph of a "
        "situation, imagining what happens, and a role play from it, Tarea 3 commenting on the data "
        "of a survey and comparing it with one's own view. Natural speech at normal pace, with "
        "arguments, concessions, hypotheses, and precise words.",
        ("Negotiating a decision", "Describing a picture", "Explaining data"),
    ),
    "C1": SpeakingLevel(
        "As in the speaking part of the DELE C1: Tarea 1 presenting the content of a text read in the "
        "preparation, Tarea 2 a conversation on it with the examiner, Tarea 3 a negotiation in which "
        "the learner chooses among proposals and defends the choice. Fluent, precise, and idiomatic; "
        "expect developed arguments and press the learner to go deeper.",
        ("Talking about a text", "Discussing a question", "Negotiating a decision"),
    ),
    "C2": SpeakingLevel(
        "As in the speaking part of the DELE C2: Tarea 1 a presentation drawn from several texts and "
        "a conversation on it, Tarea 2 a conversation on a theme from graphics or texts, Tarea 3 an "
        "open debate with the examiner, defending a position. Speak as an educated native speaker, "
        "with idiom, nuance, and a challenging line of argument.",
        ("Talking about a text", "Discussing a question", "Negotiating a decision"),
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
