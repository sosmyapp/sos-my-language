"""How the TOPIK speaking test (한국어능력시험 말하기 평가) goes at each level, and the first line of
each task of it as a built-in topic.

Taken from the NIIED's sample questions of the TOPIK speaking test, whose six questions rise from
beginner (1-2) to intermediate (3-4) and advanced (5-6), and from the TOPIK-CEFR alignment, which
puts levels 1 to 6 at A1 to C2. The questions are numbered as the test numbers them, so that the
tutor, and later a mock exam, holds them as they are.
"""

from ..base import SpeakingLevel

OPENERS = {
    "Questions about you": "안녕하세요. 먼저 몇 가지 질문을 할게요. 이름이 뭐예요? 어느 나라에서 왔어요?",
    "Asking and answering on a theme": "오늘 주제는 음식이에요. 제가 먼저 물어볼게요. 아침에 보통 뭘 먹어요? 그다음에 저한테 물어보세요.",
    "Making requests": "여기는 사무실이에요. 제가 단어를 말하면 그걸로 부탁해 보세요. 첫 번째 단어는 '볼펜'이에요.",
    "Telling about your life": "집에 대해 조금 이야기해 주세요. 어디에 살아요? 집의 어떤 점이 좋아요?",
    "Describing a picture": "사진에서 가족이 공원에서 소풍을 하고 있어요. 사람들이 뭘 하고 있는지, 기분이 어떤지 이야기해 주세요.",
    "Planning something together": "다음 주에 친구 안나 생일이에요. 우리 같이 작은 파티를 준비할까요? 언제 시간 있어요?",
    "A role play": "옷 가게에서 재킷을 바꾸고 싶어요. 저는 점원이에요. 어서 오세요, 무엇을 도와드릴까요?",
    "Quick replies": "제가 한 문장을 말하면 바로 대답해 주세요. 시작할게요. 저기요, 이 자리 비어 있어요?",
    "Giving a short talk": "주제는 '학교 체육'입니다. 자신의 경험, 고향에서는 어떤지, 그리고 생각을 이야기해 주세요. 시작하세요.",
    "Discussing a question": "오늘의 질문입니다. 도시 중심가에서 자동차를 금지해야 할까요? 어떻게 생각하세요?",
    "Explaining data": "한 조사에 따르면 젊은 사람의 60%는 뉴스를 인터넷으로만 보고, 신문으로 보는 사람은 10%뿐입니다. 이 결과를 설명해 주세요.",
    "Talking about a text": "짧은 글에 따르면 주 4일 근무를 하는 회사가 늘고 있습니다. 직원들은 만족하지만 일부 고객은 불만이 있습니다. 이 글의 중요한 내용은 무엇이라고 생각하세요?",
    "Negotiating a decision": "우리 시에 새 사업을 하나 할 돈이 있습니다. 공원, 도서관, 자전거 도로 중 하나를 골라야 해요. 무엇을 제안하시겠어요?",
}


SPEAKING_LEVELS = {
    "A1": SpeakingLevel(
        "As in the beginner questions of the TOPIK speaking test, at level 1: 질문에 대답하기 (1), "
        "answering a simple question about oneself or daily life in two or three sentences, and "
        "그림 보고 역할 수행하기 (2), playing one side of an everyday exchange from a picture (a shop, a "
        "restaurant). Speak slowly in 해요체, in very short sentences with the most common words; one "
        "simple question at a time.",
        {t: OPENERS[t] for t in ("Questions about you", "A role play")},
    ),
    "A2": SpeakingLevel(
        "As in the beginner and first intermediate questions of the TOPIK speaking test, at level 2: "
        "질문에 대답하기 (1), 그림 보고 역할 수행하기 (2), and the start of 그림 보고 이야기하기 (3), "
        "telling what happens in a few pictures in order. Short sentences in 해요체 with past and "
        "future tenses and -고, -아서/어서, -(으)면; everyday words of the beginner word list.",
        {t: OPENERS[t] for t in ("Questions about you", "A role play", "Describing a picture")},
    ),
    "B1": SpeakingLevel(
        "As in the intermediate questions of the TOPIK speaking test, at level 3: 그림 보고 이야기하기 "
        "(3), telling a story from a series of pictures with connected sentences, and 대화 완성하기 "
        "(4), listening to a short exchange and going on with it, giving one's view with a reason. "
        "Connected sentences with the grammar of the intermediate list (-는데, -(으)니까, -기 때문에).",
        {t: OPENERS[t] for t in ("Describing a picture", "Quick replies")},
    ),
    "B2": SpeakingLevel(
        "As in the intermediate questions of the TOPIK speaking test, at level 4: 그림 보고 이야기하기 "
        "(3) with the feelings and reasons of the people, and 대화 완성하기 (4) on social themes, "
        "giving and supporting an opinion; with the first of 자료 해석하기 (5), explaining a chart. "
        "Natural speech at normal pace, in formal and informal styles, with precise words.",
        {t: OPENERS[t] for t in ("Describing a picture", "Quick replies", "Explaining data")},
    ),
    "C1": SpeakingLevel(
        "As in the advanced questions of the TOPIK speaking test, at level 5: 자료 해석하기 (5), "
        "explaining the figures of a chart, their causes, and what follows from them, and 의견 "
        "제시하기 (6), giving a structured opinion on a social question with reasons and examples. "
        "Fluent, precise speech in the formal style (-습니다, -ㄴ다), with Sino-Korean words of "
        "society and science.",
        {t: OPENERS[t] for t in ("Explaining data", "Discussing a question")},
    ),
    "C2": SpeakingLevel(
        "As in the advanced questions of the TOPIK speaking test, at level 6: 자료 해석하기 (5) and "
        "의견 제시하기 (6) answered fully, logically, and in the register of a public talk, weighing "
        "both sides and drawing a conclusion. Speak as an educated native speaker, with idioms and "
        "nuance; challenge the learner's arguments.",
        {t: OPENERS[t] for t in ("Explaining data", "Discussing a question")},
    ),
}
