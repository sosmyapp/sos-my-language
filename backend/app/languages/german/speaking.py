"""How the speaking part (Sprechen) of the Goethe-Zertifikat goes at each level, and the first
line of each task of it as a built-in topic.

Taken from the Goethe-Institut's model papers (Modellsätze) of Start Deutsch 1 / Goethe-Zertifikat A1
to C1 and the description of the Goethe-Zertifikat C2: Großes Deutsches Sprachdiplom. The parts are
named as the exam names them, so that the tutor, and later a mock exam, holds them as they are.
"""

from ..base import SpeakingLevel

SPEAKING_LEVELS = {
    "A1": SpeakingLevel(
        "As in the speaking part of Start Deutsch 1 (Goethe-Zertifikat A1), held in a group: Teil 1 "
        "sich vorstellen (name, age, country, home, languages, job, hobbies), Teil 2 asking for and "
        "giving information on an everyday theme with a word card each (Essen, Einkaufen, Freizeit), "
        "Teil 3 making a request with a picture card and reacting to one. Speak slowly and clearly, "
        "in very short sentences with the most common words; ask one simple question at a time and "
        "accept answers of a few words.",
        ("Questions about you", "Asking and answering on a theme", "Making requests"),
    ),
    "A2": SpeakingLevel(
        "As in the speaking part of the Goethe-Zertifikat A2, held in pairs: Teil 1 asking each other "
        "questions on four word cards (Geburtstag, Wohnort, Beruf…), Teil 2 telling about one's life "
        "from a card with four prompts (e.g. what you eat, where you shop), Teil 3 planning something "
        "together with two diaries, agreeing on a time. Short, simple sentences in Präsens and "
        "Perfekt, with weil, dass and wenn; everyday words of home, work, shopping, and free time.",
        ("Questions about you", "Telling about your life", "Planning something together"),
    ),
    "B1": SpeakingLevel(
        "As in the speaking part of the Goethe-Zertifikat B1, held in pairs: Teil 1 planning something "
        "together along four points (gemeinsam etwas planen), Teil 2 a presentation of a theme along "
        "five slides: one's experience, the situation in one's country, pros and cons, and one's "
        "opinion, Teil 3 reacting to the partner's presentation with feedback and a question. "
        "Connected, clear sentences with reasons and examples; ask the learner to justify and to "
        "react, and keep to familiar topics of daily life, work, and society.",
        ("Planning something together", "Giving a short talk"),
    ),
    "B2": SpeakingLevel(
        "As in the speaking part of the Goethe-Zertifikat B2, held in pairs: Teil 1 a talk of about "
        "four minutes on one of two themes (Vortrag halten), structured with an introduction, "
        "examples, pros and cons, and a conclusion, followed by questions; Teil 2 a discussion of a "
        "question of public interest, giving and defending an opinion and reacting to arguments. "
        "Natural speech at normal pace, with arguments, concessions, and precise words.",
        ("Giving a short talk", "Discussing a question"),
    ),
    "C1": SpeakingLevel(
        "As in the speaking part of the Goethe-Zertifikat C1: Teil 1 a talk of three to four minutes "
        "on a theme of society, science, or work (Vortrag), with examples, a weighing of positions, "
        "and a conclusion, followed by questions; Teil 2 a conversation weighing the pros and cons "
        "of the options of a proposal and negotiating a decision together. Fluent, nuanced, and "
        "idiomatic, with complex sentences; expect the learner to argue at length and to answer "
        "precisely.",
        ("Giving a short talk", "Negotiating a decision"),
    ),
    "C2": SpeakingLevel(
        "As in the speaking part of the Goethe-Zertifikat C2: Großes Deutsches Sprachdiplom: Teil 1 a "
        "talk on a demanding theme, with a structured argument and a follow-up conversation, Teil 2 a "
        "discussion in which the learner takes a position, refutes counterarguments, and steers the "
        "talk to a result. Speak as an educated native speaker, with idiom, irony, and fine shades of "
        "meaning; challenge the learner's arguments.",
        ("Giving a short talk", "Discussing a question"),
    ),
}

OPENERS = {
    "Questions about you": "Guten Tag! Wir fangen mit ein paar Fragen zu Ihrer Person an. Wie heißen Sie, und woher kommen Sie?",
    "Asking and answering on a theme": "Unser Thema ist „Essen und Trinken“. Ich fange an: Was essen Sie gern zum Frühstück? Danach fragen Sie mich.",
    "Making requests": "Wir sind im Büro. Ich sage ein Wort, und Sie bitten mich um etwas. Das erste Wort ist „Kugelschreiber“.",
    "Telling about your life": "Erzählen Sie mir bitte etwas über Ihre Wohnung. Wo wohnen Sie, und wie gefällt es Ihnen dort?",
    "Describing a picture": "Auf dem Foto sieht man eine Familie beim Picknick im Park. Beschreiben Sie bitte: Was machen die Leute, und wie geht es ihnen?",
    "Planning something together": "Unsere Freundin Anna hat nächste Woche Geburtstag. Wollen wir zusammen eine kleine Party planen? Wann hast du Zeit?",
    "A role play": "Sie sind in einem Kleidergeschäft und möchten eine Jacke umtauschen. Ich bin der Verkäufer. Guten Tag, wie kann ich Ihnen helfen?",
    "Quick replies": "Ich sage einen Satz, und Sie antworten sofort. Fangen wir an: Entschuldigung, ist dieser Platz noch frei?",
    "Giving a short talk": "Ihr Thema ist „Sport in der Schule“. Erzählen Sie von Ihren Erfahrungen, wie es in Ihrem Land ist und was Sie davon halten. Bitte beginnen Sie.",
    "Discussing a question": "Unsere Frage heute: Sollten Autos in den Innenstädten verboten werden? Was meinen Sie dazu?",
    "Explaining data": "Eine Umfrage zeigt: 60 Prozent der jungen Leute lesen Nachrichten nur im Internet, nur 10 Prozent in der Zeitung. Was sagen Ihnen diese Zahlen?",
    "Talking about a text": "Ein kurzer Text sagt: Immer mehr Firmen erlauben die Vier-Tage-Woche. Die Mitarbeiter sind zufriedener, aber manche Kunden beschweren sich. Was sind für Sie die wichtigsten Punkte?",
    "Negotiating a decision": "Unsere Stadt hat Geld für ein neues Projekt: einen Park, eine Bibliothek oder mehr Radwege. Wir müssen uns für eins entscheiden. Was schlagen Sie vor?",
}
