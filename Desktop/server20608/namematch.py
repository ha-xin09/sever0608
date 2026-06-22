# 초성 획수
CHO_STROKES = {
    'ㄱ': 2, 'ㄲ': 4, 'ㄴ': 2, 'ㄷ': 3, 'ㄸ': 6,
    'ㄹ': 5, 'ㅁ': 4, 'ㅂ': 4, 'ㅃ': 8, 'ㅅ': 2,
    'ㅆ': 4, 'ㅇ': 1, 'ㅈ': 3, 'ㅉ': 6, 'ㅊ': 4,
    'ㅋ': 3, 'ㅌ': 4, 'ㅍ': 4, 'ㅎ': 3
}

# 중성 획수
JUNG_STROKES = {
    'ㅏ': 2, 'ㅐ': 3, 'ㅑ': 3, 'ㅒ': 4, 'ㅓ': 2,
    'ㅔ': 3, 'ㅕ': 3, 'ㅖ': 4, 'ㅗ': 2, 'ㅘ': 4,
    'ㅙ': 5, 'ㅚ': 3, 'ㅛ': 3, 'ㅜ': 2, 'ㅝ': 4,
    'ㅞ': 5, 'ㅟ': 3, 'ㅠ': 3, 'ㅡ': 1, 'ㅢ': 2,
    'ㅣ': 1
}

# 종성 획수
JONG_STROKES = {
    '': 0,
    'ㄱ': 2, 'ㄲ': 4, 'ㄳ': 4, 'ㄴ': 2, 'ㄵ': 5,
    'ㄶ': 5, 'ㄷ': 3, 'ㄹ': 5, 'ㄺ': 7, 'ㄻ': 9,
    'ㄼ': 9, 'ㄽ': 7, 'ㄾ': 9, 'ㄿ': 9, 'ㅀ': 8,
    'ㅁ': 4, 'ㅂ': 4, 'ㅄ': 6, 'ㅅ': 2, 'ㅆ': 4,
    'ㅇ': 1, 'ㅈ': 3, 'ㅊ': 4, 'ㅋ': 3, 'ㅌ': 4,
    'ㅍ': 4, 'ㅎ': 3
}

CHO_LIST = list(CHO_STROKES.keys())
JUNG_LIST = list(JUNG_STROKES.keys())
JONG_LIST = list(JONG_STROKES.keys())


def get_stroke(ch):
    """한 글자의 획수 계산"""
    code = ord(ch) - ord('가')

    cho = code // 588
    jung = (code % 588) // 28
    jong = code % 28

    cho_char = CHO_LIST[cho]
    jung_char = JUNG_LIST[jung]
    jong_char = JONG_LIST[jong]

    return (
        CHO_STROKES[cho_char]
        + JUNG_STROKES[jung_char]
        + JONG_STROKES[jong_char]
    )


def make_sequence(name1, name2):
    """이름을 번갈아 배치"""
    result = []

    max_len = max(len(name1), len(name2))

    for i in range(max_len):
        if i < len(name1):
            result.append(get_stroke(name1[i]))
        if i < len(name2):
            result.append(get_stroke(name2[i]))

    return result


def compatibility_score(numbers):
    """궁합 점수 계산 과정 """

    result = []

    while len(numbers) > 2:
        new_numbers = []

        for i in range(len(numbers) - 1):
            new_numbers.append((numbers[i] + numbers[i + 1]) % 10)

        numbers = new_numbers
        result.append(numbers)

    result.append(numbers[0]*10+numbers[1])
    return result
