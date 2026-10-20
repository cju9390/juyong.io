import random
import sqlite3
import os
import pickle
import numpy as np

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'guild.db')

_models_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'models.pkl')
with open(_models_path, 'rb') as _f:
    ML_MODELS = pickle.load(_f)

# =============================================
# 1. 질문지 정의
# =============================================
ALL_QUESTIONS = [
"여관에서 마주친 낯선 방랑자와도 스스럼없이 파티를 맺는다.",
"틈날 때마다 미지의 마도서나 대륙의 전설을 탐구한다.",
"사연 있는 마을 사람의 부탁을 들으면 깊이 이입해 슬퍼한다.",
"던전 공략 시 예비 탈출로와 2차 플랜까지 꼼꼼히 세워둔다.",
"드래곤의 포효 앞에서도 좀처럼 평정심을 잃지 않는다.",
"대규모 연회에서 낯선 영주보다 아는 동료와 주로 어울린다.",
"평소 가보고 싶던 던전의 위치나 몬스터의 약점을 미리 파악해둔다.",
"낡은 장비나 전리품을 보며 지난 모험의 향수에 자주 젖는다.",
"양피지에 오늘의 사냥 동선과 할 일 목록을 꼼꼼히 적어둔다.",
"타격이 한 번 빗나간 것만으로도 내 무력에 깊은 회의감을 느낀다.",
"주점 구석의 흥미로운 장비를 찬 이에게 스스럼없이 말을 건다.",
"마법의 근원보단 당장 눈앞의 고블린 처치가 훨씬 중요하다.",
"전장에서 연민보다 생존 확률과 전술적 이득을 먼저 계산한다.",
"정해진 순찰로보다 그날의 직감에 따라 즉흥적인 모험을 즐긴다.",
"새로운 길드 마스터에게 내 첫인상이 어떨지 크게 신경 쓰지 않는다.",
"수십 명이 모이는 대규모 레이드나 영지전 참여가 몹시 즐겁다.",
"결말이 잘린 고대 전설에 내 상상력을 덧붙이는 것을 좋아한다.",
"내가 영웅이 되기보다 후방 버프 지원으로 동료를 살렸을 때 더 뿌듯하다.",
"찍고 싶은 스킬 트리가 너무 많아 레벨업 때마다 극심하게 갈등한다.",
"순조로운 마차 호위 중에도 매복을 걱정하며 끊임없이 최악을 대비한다.",
"파티장으로서 오더를 내리기보단 내 역할을 묵묵히 지원하길 원한다.",
"전설의 무기에 새겨진 아름다운 세공 같은 미적 요소엔 일절 관심 없다.",
"감정적인 기사들보다 피도 눈물도 없는 철저한 지휘관이 낫다고 본다.",
"무기 수리와 포션 정리를 다 끝내야만 안심하고 휴식을 취한다.",
"영주와 원로 마법사들이 파벌을 갈라 싸우는 걸 구경하는 게 재밌다.",
"용병 길드에 들어설 때 시선을 피하려 낡은 후드를 깊게 눌러쓴다.",
"희귀템을 줍고 환호하다가도 금세 우울해질 만큼 기분 변화가 극심하다.",
"캐스팅이 느리거나 짐을 제때 못 싸는 동료를 보면 참기 힘들다.",
"의뢰 마감 기한이 넉넉해도 꼭 임박해서야 황급히 장비를 챙겨 뛰쳐나간다.",
"언데드를 벨 때마다 저승이나 영혼의 쉼터에 대한 호기심을 느낀다.",
"고독한 미궁 탐험보다 시끌벅적한 동료들과 항상 함께 있고 싶다.",
"현자들이 마나의 기원을 강연하면 몇 분도 못 가 심하게 지루해한다.",
"엘프나 드워프 같은 이종족의 기구한 삶에도 깊이 공감한다.",
"가담할 진영을 고르거나 서약을 맺는 중대한 결정을 마감 직전까지 미룬다.",
"한 번 선택을 내리면 뒤돌아보거나 후회하지 않는다.",
"고된 토벌 직후엔 조용한 휴식보다 왁자지껄한 주점 파티가 더 활력이 된다.",
"던전의 금화 더미보다 잊혀진 제국의 유적이나 벽화 전람회가 더 좋다.",
"동료가 왜 시무룩하거나 욱하는지 그 심리를 도통 짚어낼 수 없다.",
"아침에 눈을 뜨면 약초 채집 동선과 할 일들을 양피지에 항목별로 정리한다.",
"내 무력과 맷집에 대한 자신감이 있어 전장 한복판에서도 위축되지 않는다.",
"먼 길을 떠난 동료에게 마법 통신구를 먼저 거는 것을 왠지 꺼린다.",
"빛의 성기사임에도 흑마법사가 왜 타락을 선택했는지 이념적으로 깊게 사색한다.",
"상대방이 서운해할 상황이라도 파티의 승리를 위해 쓴소리를 아끼지 않는다.",
"산사태로 작전 일정이 꼬여도 원래 합류 날짜를 맞추려 지독히 집착한다.",
"풋내기 시절 아군에게 파이어볼을 오폭했던 실수가 아직도 가끔 나를 찌른다.",
"술집 테이블을 치며 '오늘 저녁 레이드 가자!'고 먼저 나서서 분위기를 주도한다.",
"냉정해야 할 전장에서도 피를 보면 치솟는 분노와 공포에 통제력을 잃는다.",
"동료가 실수로 포션을 깨트려도 슬쩍 감싸주며 무안하지 않게 돕는다.",
"꾸준한 훈련보단 실전 위기에서 직감과 폭발력으로 궁극기를 뽑아낸다.",
"사람들이 나를 영웅이라 추켜세울수록 언젠가 밑천이 드러날까 두렵다.",
"연합 작전보다 험난한 오지에서 홀로 구르는 고독한 헌터 일이 더 끌린다.",
"마나의 본질 같은 건 굳이 고뇌할 필요 없다고 생각한다.",
"으스스한 숲속 수련장보다 상인과 무기 소리로 가득한 성채 도시에 있을 때 활기가 넘친다.",
"결계 진을 칠 때 아무리 급해도 기초 룬부터 끝까지 요령을 부리지 않는다.",
"쏟아지는 의뢰와 길드 갈등, 거덜 난 보급품 등 수십 가지 압박에 종종 숨이 막힌다.",
"마을 어귀에서 처음 보는 여행자 무리에게 먼저 다가가 통성명을 건넨다.",
"교단이 금지한 마법서를 볼 때마다 억누를 수 없는 호기심을 느낀다.",
"에픽 무기를 얻을 기회가 와도 더 절실해 보이는 동료에게 기꺼이 양보한다.",
"강제적 데드라인이 주어지면 압박감에 제 기량을 발휘하지 못한다.",
"굶주린 마수 소굴 한복판에 떨어져도 '어떻게든 살아서 뚫으리라' 근거 없이 확신한다.",
]

# =============================================
# 2. 상수 정의
# =============================================

# 지표별 질문 번호 (1-based)
TRAIT_INDICES = {
    'EI': [1, 6, 11, 16, 21, 26, 31, 36, 41, 46, 51, 56],
    'NS': [2, 7, 12, 17, 22, 27, 32, 37, 42, 47, 52, 57],
    'TF': [3, 8, 13, 18, 23, 28, 33, 38, 43, 48, 53, 58],
    'JP': [4, 9, 14, 19, 24, 29, 34, 39, 44, 49, 54, 59],
}

STAT_NAMES = ["무 력 ", "마 력 ", "신성력", "민첩성", "통솔력", "생존력"]
STAT_COLUMN_NAMES = ['atk', 'mag', 'holy', 'dex', 'lead', 'sur']
STAT_KOREAN_NAMES = ['무력', '마력', '신성력', '민첩성', '통솔력', '생존력']

# MBTI별 직업 특성 보너스 [atk, mag, holy, dex, lead, sur]
MBTI_STAT_BONUS = {
    "INTJ": [0, 2, 0, 0, 0, 0],   # 대마법사: 마력
    "INTP": [0, 2, 0, 0, 0, 0],   # 연금술사: 마력
    "ENTJ": [0, 0, 0, 0, 2, 0],   # 총사령관: 통솔력
    "ENTP": [0, 1, 0, 1, 0, 0],   # 환영술사: 마력+민첩 (임기응변)
    "INFJ": [0, 0, 2, 0, 0, 0],   # 예언자: 신성력
    "INFP": [0, 1, 1, 0, 0, 0],   # 바드: 마력+신성력 (감성 마법)
    "ENFJ": [0, 0, 2, 0, 0, 0],   # 성기사: 신성력
    "ENFP": [0, 0, 0, 2, 0, 0],   # 유랑객: 민첩성
    "ISTJ": [0, 0, 0, 0, 0, 2],   # 수호기사: 생존력
    "ISFJ": [0, 0, 2, 0, 0, 0],   # 성직자: 신성력
    "ESTJ": [0, 0, 0, 0, 2, 0],   # 길드마스터: 통솔력
    "ESFJ": [0, 0, 2, 0, 0, 0],   # 치유사: 신성력
    "ISTP": [0, 0, 0, 2, 0, 0],   # 어쌔신: 민첩성
    "ISFP": [0, 0, 1, 0, 0, 1],   # 드루이드: 신성력+생존력 (자연)
    "ESTP": [2, 0, 0, 0, 0, 0],   # 격투가: 무력
    "ESFP": [0, 0, 0, 1, 1, 0],   # 어릿광대: 민첩+통솔 (분위기메이커)
}

MBTI_FEATURES = {
    "INTJ": {
        "image": "INTJ.png",
        "job": "대마법사(Archmage)",
        "passive": ["치밀한 설계 - 전투 시작 전 적 행동 패턴 3턴치 예측"],
        "skill":   ["치명적 타격 - 분석된 약점에 치명적 집중 마법 발동"],
        "passive_image": "mbti_icons/INTJ_passive.png",
        "skill_image":   "mbti_icons/INTJ_skill.png",
    },
    "INTP": {
        "image": "INTP.png",
        "job": "연금술사(Alchemist)",
        "passive": ["기발한 실험 - 포션 조합마다 예상 외 효과 발생"],
        "skill":   ["불확실한 폭약 - 검증 안 된 실험 포션 투척, 효과는 본인도 모름"],
        "passive_image": "mbti_icons/INTP_passive.png",
        "skill_image":   "mbti_icons/INTP_skill.png",
    },
    "ENTJ": {
        "image": "ENTJ.png",
        "job": "총사령관(Commander)",
        "passive": ["단호한 지시 - 지시 따른 아군의 행동력·피해량 증가"],
        "skill":   ["냉철한 최적화 - 파티 전체 행동 순서 강제 최적화"],
        "passive_image": "mbti_icons/ENTJ_passive.png",
        "skill_image":   "mbti_icons/ENTJ_skill.png",
    },
    "ENTP": {
        "image": "ENTP.png",
        "job": "환영술사(Illusionist)",
        "passive": ["기묘한 변칙 - 같은 스킬 반복 시 효과가 예상 밖으로 변형"],
        "skill":   ["유쾌한 혼돈 - 전장 상황 통째로 뒤집어 적 전체 혼란 유발"],
        "passive_image": "mbti_icons/ENTP_passive.png",
        "skill_image":   "mbti_icons/ENTP_skill.png",
    },
    "INFJ": {
        "image": "INFJ.png",
        "job": "예언자(Oracle)",
        "passive": ["고요한 예지 - 다음 적 행동을 1턴 먼저 감지"],
        "skill":   ["따스한 정화 - 아군 상태이상·멘탈 붕괴 전체 조용히 회복"],
        "passive_image": "mbti_icons/INFJ_passive.png",
        "skill_image":   "mbti_icons/INFJ_skill.png",
    },
    "INFP": {
        "image": "INFP.png",
        "job": "바드(Bard)",
        "passive": ["숭고한 의지 - 보스급 적 앞에서도 패닉 면역"],
        "skill":   ["서글픈 선율 - 정령 선율로 적 집중력 붕괴 + 아군 힐"],
        "passive_image": "mbti_icons/INFP_passive.png",
        "skill_image":   "mbti_icons/INFP_skill.png",
    },
    "ENFJ": {
        "image": "ENFJ.png",
        "job": "성기사(Paladin)",
        "passive": ["자비로운 수호 - 아군 피해 일부를 자동으로 대신 흡수"],
        "skill":   ["강력한 결속 - HP 소모해 파티 전체 보호막 + 사기 폭발"],
        "passive_image": "mbti_icons/ENFJ_passive.png",
        "skill_image":   "mbti_icons/ENFJ_skill.png",
    },
    "ENFP": {
        "image": "ENFP.png",
        "job": "유랑객(Wanderer)",
        "passive": ["뜻밖의 발견 - 미탐색 구역 진입 시 랜덤 버프 발동"],
        "skill":   ["넘치는 활력 - 파티 전체 활력 폭발, 행동력 대폭 상승"],
        "passive_image": "mbti_icons/ENFP_passive.png",
        "skill_image":   "mbti_icons/ENFP_skill.png",
    },
    "ISTJ": {
        "image": "ISTJ.png",
        "job": "수호 기사(Guardian)",
        "passive": ["견고한 정석 - 정석 포지션 유지 시 피해 감소 지속"],
        "skill":   ["끈질긴 불굴 - 빈사 상태에서도 1회 버팀, 이후 반격"],
        "passive_image": "mbti_icons/ISTJ_passive.png",
        "skill_image":   "mbti_icons/ISTJ_skill.png",
    },
    "ISFJ": {
        "image": "ISFJ.png",
        "job": "성직자(Cleric)",
        "passive": ["세심한 헌신 - 아군 HP 낮을수록 조용히 힐량 증가"],
        "skill":   ["포근한 보호 - 파티 전체에 소리 없이 버프·보호막 전개"],
        "passive_image": "mbti_icons/ISFJ_passive.png",
        "skill_image":   "mbti_icons/ISFJ_skill.png",
    },
    "ESTJ": {
        "image": "ESTJ.png",
        "job": "길드 마스터(Guild Master)",
        "passive": ["엄격한 규칙 - 파티가 지시 따를수록 행동력 누적 증가"],
        "skill":   ["과감한 돌파 - 목표 지점까지 최단경로 강행 돌파"],
        "passive_image": "mbti_icons/ESTJ_passive.png",
        "skill_image":   "mbti_icons/ESTJ_skill.png",
    },
    "ESFJ": {
        "image": "ESFJ.png",
        "job": "치유사(Healer)",
        "passive": ["다정한 치유 - 아군 회복할수록 파티 전체 사기 상승"],
        "skill":   ["간절한 구원 - 위기 아군 1인 집중 긴급 힐 + 상태이상 해제"],
        "passive_image": "mbti_icons/ESFJ_passive.png",
        "skill_image":   "mbti_icons/ESFJ_skill.png",
    },
    "ISTP": {
        "image": "ISTP.png",
        "job": "어쌔신(Assassin)",
        "passive": ["날카로운 통찰 - 전투 시작 시 적 약점 냉정하게 자동 파악"],
        "skill":   ["은밀한 암습 - 그림자 속 대기 후 결정적 순간 치명타 1격"],
        "passive_image": "mbti_icons/ISTP_passive.png",
        "skill_image":   "mbti_icons/ISTP_skill.png",
    },
    "ISFP": {
        "image": "ISFP.png",
        "job": "드루이드(Druid)",
        "passive": ["깊은 교감 - 야외 필드에서 MP·HP 자동 회복"],
        "skill":   ["거친 해방 - 분노한 자연 해방, 폭발적 광역 피해"],
        "passive_image": "mbti_icons/ISFP_passive.png",
        "skill_image":   "mbti_icons/ISFP_skill.png",
    },
    "ESTP": {
        "image": "ESTP.png",
        "job": "격투가(Fighter)",
        "passive": ["뜨거운 투지 - HP 낮을수록 공격력·반응속도 상승"],
        "skill":   ["기민한 차단 - 즉흥 판단으로 적 다음 행동 강제 차단"],
        "passive_image": "mbti_icons/ESTP_passive.png",
        "skill_image":   "mbti_icons/ESTP_skill.png",
    },
    "ESFP": {
        "image": "ESFP.png",
        "job": "어릿광대(Jester)",
        "passive": ["화려한 즉흥 - 같은 스킬도 쓸 때마다 효과가 달라짐"],
        "skill":   ["떠들썩한 광란 - 적 전체 혼란 + 아군 사기 폭발적 상승"],
        "passive_image": "mbti_icons/ESFP_passive.png",
        "skill_image":   "mbti_icons/ESFP_skill.png",
    },
}


# =============================================
# 3. 질문지 생성
# =============================================

def build_random_questionnaire(n_per_trait=4, seed=None):
    """각 지표에서 n_per_trait개씩 랜덤 추출 → 총 16문항 반환"""
    if seed is not None:
        random.seed(seed)
    selected = []
    for trait, indices in TRAIT_INDICES.items():
        for idx in random.sample(indices, n_per_trait):
            selected.append((trait, idx, ALL_QUESTIONS[idx - 1]))
    random.shuffle(selected)
    return selected


def get_questions():
    return build_random_questionnaire(n_per_trait=4)


# =============================================
# 4. 스탯 계산
# =============================================

def get_only_rpg_stats(prob_E, prob_N, prob_T, prob_J):
    """MBTI 확률값(0~1)을 받아 RPG 기본 능력치 리스트 반환"""
    prob_I = 1.0 - prob_E
    prob_S = 1.0 - prob_N
    prob_F = 1.0 - prob_T
    prob_P = 1.0 - prob_J
    return [
        round(((prob_S + prob_T) / 2.0) * 9 + 1),  # 무력
        round(((prob_N + prob_I) / 2.0) * 9 + 1),  # 마력
        round(((prob_F + prob_J) / 2.0) * 9 + 1),  # 신성력
        round(((prob_P + prob_E) / 2.0) * 9 + 1),  # 민첩성
        round(((prob_E + prob_J) / 2.0) * 9 + 1),  # 통솔력
        round(((prob_S + prob_I) / 2.0) * 9 + 1),  # 생존력
    ]


def apply_stat_bonus(mbti, stats_list):
    """MBTI 직업 특성 보너스를 적용해 최대 10으로 제한한 리스트 반환"""
    bonus = MBTI_STAT_BONUS.get(mbti, [0] * 6)
    return [min(10, stats_list[i] + bonus[i]) for i in range(6)]


def get_stat_formulas():
    """각 능력치의 MBTI 구성 공식 리스트 반환"""
    return [
        "S (감각) + T (사고)",   # 무력
        "N (직관) + I (내향)",   # 마력
        "F (감정) + J (판단)",   # 신성력
        "P (인식) + E (외향)",   # 민첩성
        "E (외향) + J (판단)",   # 통솔력
        "S (감각) + I (내향)",   # 생존력
    ]


# =============================================
# 5. MBTI 판정
# =============================================

def calculate_mbti_and_ratios(user_answers):
    """ML 모델로 MBTI 문자열과 비율 dict 반환"""
    mbti = ""
    ratios = {}
    mapping = [('E', 'I', 'EI'), ('N', 'S', 'NS'), ('T', 'F', 'TF'), ('J', 'P', 'JP')]
    answers = np.array(user_answers)
    for first, second, key in mapping:
        m = ML_MODELS[key]
        feat = answers[m['feature_indices']].reshape(1, -1)
        prob_first = float(m['model'].predict_proba(feat)[0][1]) * 100
        mbti += first if prob_first >= 50 else second
        ratios[first] = prob_first
        ratios[second] = 100 - prob_first
    return mbti, ratios


# =============================================
# 6. 파티 추천
# =============================================

def get_weak_stat_indices(stats_list, n=3):
    """낮은 스탯 인덱스 n개와 가장 낮은 스탯 인덱스를 반환"""
    sorted_indices = sorted(range(len(stats_list)), key=lambda i: stats_list[i])
    return sorted_indices[:n], sorted_indices[0]


def query_best_member(cursor, col, exclude_jobs):
    """특정 스탯이 가장 높은 유저를 DB에서 조회 (이미 뽑힌 job 제외)"""
    if exclude_jobs:
        placeholders = ','.join(['?'] * len(exclude_jobs))
        query = f"""SELECT name, job, mbti, img_url, atk, mag, holy, dex, lead, sur FROM users
                    WHERE job NOT IN ({placeholders})
                    ORDER BY {col} DESC LIMIT 1"""
        cursor.execute(query, exclude_jobs)
    else:
        query = f"""SELECT name, job, mbti, img_url, atk, mag, holy, dex, lead, sur FROM users
                    ORDER BY {col} DESC LIMIT 1"""
        cursor.execute(query)
    return cursor.fetchone()


def build_member_dict(row, target_stat_name):
    """DB row를 파티원 dict로 변환"""
    return {
        "name": row["name"],
        "job": row["job"],
        "mbti": row["mbti"],
        "img_url": row["img_url"],
        "target_stat": target_stat_name,
        "stats": [row["atk"], row["mag"], row["holy"], row["dex"], row["lead"], row["sur"]],
    }


def get_recommended_party(stats_list):
    """
    stats_list: [atk, mag, holy, dex, lead, sur] 형태의 리스트
    반환: (파티원 dict 리스트, 가장 낮은 스탯 한글명)
    """
    weak_indices, lowest_idx = get_weak_stat_indices(stats_list)
    low_stat_name = STAT_KOREAN_NAMES[lowest_idx]
    recommendations = []

    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        c = conn.cursor()

        already_picked_jobs = []
        for idx in weak_indices:
            col = STAT_COLUMN_NAMES[idx]
            row = query_best_member(c, col, already_picked_jobs)
            if row:
                recommendations.append(build_member_dict(row, STAT_KOREAN_NAMES[idx]))
                already_picked_jobs.append(row["job"])
    except Exception as e:
        print(f"파티원 추천 중 오류 발생: {e}")
    finally:
        if conn:
            conn.close()

    return recommendations, low_stat_name


# =============================================
# 7. 최종 결과 예측
# =============================================

def predict_result(user_answers):
    """
    user_answers: 60개 수치 리스트
    반환: result dict (mbti, job, feature, stats, formulas, ratios, party, low_stat_name)
    """
    mbti, ratios = calculate_mbti_and_ratios(user_answers)

    stats_list = get_only_rpg_stats(
        ratios['E'] / 100,
        ratios['N'] / 100,
        ratios['T'] / 100,
        ratios['J'] / 100
    )
    stats_list = apply_stat_bonus(mbti, stats_list)

    data = MBTI_FEATURES.get(mbti, MBTI_FEATURES["ISTJ"])
    party_members, low_stat_name = get_recommended_party(stats_list)

    return {
        "mbti": mbti,
        "image": data.get("image", f"{mbti}.png"),
        "job": data["job"],
        "passive": data.get("passive", []),
        "skill": data.get("skill", []),
        "passive_image": data.get("passive_image", "icon_passive.svg"),
        "skill_image": data.get("skill_image", "icon_skill.svg"),
        "stats": stats_list,
        "formulas": get_stat_formulas(),
        "ratios": ratios,
        "party": party_members,
        "low_stat_name": low_stat_name,
    }
