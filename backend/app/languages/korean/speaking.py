"""How the TOPIK speaking test (한국어능력시험 말하기 평가) goes at each level, and the first line of
each task of it as a built-in topic.

Taken from NIIED's own pages on topik.go.kr (read in December 2026): six questions in 30 minutes,
1-2 for beginners (초급), 3-4 intermediate (중급), 5-6 advanced (고급), with the preparation and
answer time of each, the official samples, and the description of each grade (1급-6급, from a score
of 0-200). Every candidate answers all six and gets one grade; a level here practises the
questions of its band, with the TOPIK-CEFR alignment putting 1급-6급 at A1-C2.
"""

from ..base import Card, ExamTask, SpeakingLevel

OPENERS = {
    "Questions about you": "안녕하세요. 먼저 몇 가지 질문을 할게요. 이름이 뭐예요? 어느 나라에서 왔어요?",
    "Asking and answering on a theme": "오늘 주제는 음식이에요. 제가 먼저 물어볼게요. 아침에 보통 뭘 먹어요? 그다음에 저한테 물어보세요.",
    "Making requests": "여기는 사무실이에요. 제가 단어를 말하면 그걸로 부탁해 보세요. 첫 번째 단어는 '볼펜'이에요.",
    "Telling about your life": "집에 대해 조금 이야기해 주세요. 어디에 살아요? 집의 어떤 점이 좋아요?",
    "Describing a scene": "사진에서 가족이 공원에서 소풍을 하고 있어요. 사람들이 뭘 하고 있는지, 기분이 어떤지 이야기해 주세요.",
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
        "TOPIK 말하기 1급",
        "As in the beginner questions of the TOPIK speaking test, at 1급 (answering simple questions "
        "on familiar daily topics): 1 질문에 대답하기, answering in 30 seconds a simple question about "
        "oneself, people close to one, one's daily routine, or plans; 2 그림 보고 역할 수행하기, taking a role "
        "in a pictured everyday situation (housing, shopping, public facilities, transport) for 40 "
        "seconds. Speak slowly in 해요체, in very short sentences with the most common words; one simple"
        " question at a time.",
        {
            "Questions about you": ExamTask(
                "1번 문항",
                "안녕하세요. 주말에 보통 뭐 해요? 누구하고 같이 해요?",
                seconds=30,
            ),
            "A role play": ExamTask(
                "2번 문항",
                "여기는 편의점이에요. 저는 점원이에요. 그림을 보고 필요한 것을 말해 보세요. 어서 오세요!",
                seconds=40,
                card=Card(
                    "scene",
                    (
                        "A convenience store",
                        "A clerk stands behind the counter",
                        "Bottles of water and bread are on the shelves",
                        "You want to buy water and bread",
                    ),
                ),
            ),
        },
    ),
    "A2": SpeakingLevel(
        "TOPIK 말하기 2급",
        "As in the beginner questions of the TOPIK speaking test, at 2급 (asking and answering on "
        "everyday topics in common social situations): 1 질문에 대답하기, a question about one's plans or "
        "experiences answered in 30 seconds; 2 그림 보고 역할 수행하기, a role of 40 seconds in an everyday "
        "situation, such as telling a taxi driver where to stop. Short sentences in 해요체 with past and"
        " future tenses and -고, -아서/어서, -(으)면; everyday words of the beginner list.",
        {
            "Questions about you": ExamTask(
                "1번 문항",
                "안녕하세요. 여행을 간다면 어디에 가고 싶어요? 거기에서 뭘 하고 싶어요?",
                seconds=30,
            ),
            "A role play": ExamTask(
                "2번 문항",
                "지금 택시를 타고 있어요. 저는 기사예요. 그림을 보고 어디에서 내리고 싶은지 말해 주세요. 손님, 학교 정문에 다 왔습니다.",
                seconds=40,
                card=Card(
                    "scene",
                    (
                        "Inside a taxi, stopped at the main gate of a university",
                        "Through the window: the main gate, a library on the left, a bank on the right",
                        "The dormitory is behind the library",
                        "You want to get off in front of the dormitory",
                    ),
                ),
            ),
        },
    ),
    "B1": SpeakingLevel(
        "TOPIK 말하기 3급",
        "As in the intermediate questions of the TOPIK speaking test, at 3급 (speaking fairly "
        "concretely on familiar social topics): 3 그림 보고 이야기하기, telling in order for 60 seconds what "
        "happens in a series of pictures on school, work, or cultural life; 4 대화 완성하기, taking one "
        "side of a conversation in a social situation and answering the other's last line "
        "(suggesting, advising, refusing) for 60 seconds. Connected sentences with the grammar of the"
        " intermediate list (-는데, -(으)니까, -기 때문에).",
        {
            "Describing a scene": ExamTask(
                "3번 문항",
                "그림을 보고 민수 씨에게 무슨 일이 있었는지 순서대로 이야기해 주세요.",
                seconds=60,
                card=Card(
                    "scene",
                    (
                        "1. Minsu practises running every morning for the company sports day",
                        "2. On the day, it starts to rain heavily",
                        "3. The race is moved into the gym",
                        "4. Minsu comes second, and his colleagues cheer for him",
                    ),
                ),
            ),
            "Quick replies": ExamTask(
                "4번 문항",
                "제가 친구예요. \"이번 주말에 같이 등산 갈래? 아침 6시에 출발하자.\" 이 말에 대답해 보세요. 가고 싶지 않으면 이유를 말하고 다른 걸 제안해도 돼요.",
                seconds=60,
            ),
        },
    ),
    "B2": SpeakingLevel(
        "TOPIK 말하기 4급",
        "As in the intermediate questions of the TOPIK speaking test, at 4급 (speaking concretely and "
        "coherently on some social topics): 3 그림 보고 이야기하기, a story from a series of pictures with the"
        " people's feelings and reasons, and 4 대화 완성하기, answering the other side's last line in a "
        "conversation on a social issue and arguing for one's own view, each in 60 seconds. Natural "
        "speech at normal pace, in formal and informal styles, with precise words.",
        {
            "Describing a scene": ExamTask(
                "3번 문항",
                "그림을 보고 지수 씨에게 있었던 일을 순서대로, 지수 씨의 마음과 함께 이야기해 주세요.",
                seconds=60,
                card=Card(
                    "scene",
                    (
                        "1. Jisu signs up for a dance contest",
                        "2. While practising, she hurts her leg",
                        "3. With a bandage on, she keeps practising slowly",
                        "4. On stage she dances, and the audience applauds",
                    ),
                ),
            ),
            "Quick replies": ExamTask(
                "4번 문항",
                "제가 여자 역할입니다. \"인주숲에 놀이공원이 생기면 관광객도 많이 오고 지역 경제에도 좋을 것 같아요.\" 남자가 되어 반대하는 입장에서 대답해 주세요.",
                seconds=60,
            ),
        },
    ),
    "C1": SpeakingLevel(
        "TOPIK 말하기 5급",
        "As in the advanced questions of the TOPIK speaking test, at 5급 (speaking fairly logically "
        "and consistently on social topics and some abstract ones): 5 자료 해석하기, explaining for 80 "
        "seconds a chart, graph, poster, or headline: what it shows, its reasons, and the outlook or "
        "a critical view; 6 의견 제시하기, giving for 80 seconds a logical opinion, or a stance for or "
        "against, on a social, abstract, or specialist issue. Fluent, precise speech in the formal "
        "style (-습니다, -ㄴ다), with Sino-Korean words of society and science.",
        {
            "Explaining data": ExamTask(
                "5번 문항",
                "화면의 자료를 보고 전기 자동차 판매량의 변화와 그 이유, 앞으로의 전망을 설명해 주십시오.",
                seconds=80,
                card=Card(
                    "data",
                    (
                        "뉴스 보도: 전기 자동차 판매량",
                        "2015년 | 6천 대",
                        "2020년 | 4만 7천 대",
                        "증가 이유 | 정부 보조금, 충전소 확대",
                        "과제 | 충전 시간, 배터리 가격",
                    ),
                ),
            ),
            "Discussing a question": ExamTask(
                "6번 문항",
                "사과란 무엇이고, 인간관계에서 사과가 왜 중요하며, 사과할 때는 어떤 태도가 필요하다고 생각하십니까?",
                seconds=80,
            ),
        },
    ),
    "C2": SpeakingLevel(
        "TOPIK 말하기 6급",
        "As in the advanced questions of the TOPIK speaking test, at 6급 (speaking logically and "
        "persuasively on social and abstract topics): 5 자료 해석하기 and 6 의견 제시하기 answered fully in 80 "
        "seconds each, in the register of a public talk, weighing both sides and drawing a "
        "conclusion. Speak as an educated native speaker, with idioms and nuance; challenge the "
        "learner's arguments.",
        {
            "Explaining data": ExamTask(
                "5번 문항",
                "화면의 자료는 어느 나라의 조사 결과라고 가정한 것입니다. 1인 가구가 늘어난 원인과 사회적 영향, 대응 방안을 설명해 주십시오.",
                seconds=80,
                card=Card(
                    "data",
                    (
                        "1인 가구 비율 (가상의 조사)",
                        "20년 전 | 15%",
                        "10년 전 | 23%",
                        "현재 | 31%",
                        "주요 원인 | 결혼 연령 상승, 고령화",
                    ),
                ),
            ),
            "Discussing a question": ExamTask(
                "6번 문항",
                "인공지능이 쓴 글이나 그림에도 저작권을 인정해야 한다는 주장이 있습니다. 이에 대한 찬반 입장을 정하고 논리적으로 말씀해 주십시오.",
                seconds=80,
            ),
        },
    ),
}
