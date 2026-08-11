import re

def input_numbers(words : str) -> list:

    NUMBER_PATTERN = r"^\d+(\s+\d+)*$"

    while True:
        text = input(words).strip()
        if re.match(NUMBER_PATTERN, text):
            return [int(x) for x in text.split()]

        print("숫자와 띄어쓰기만 입력하세요! ")

def input_number(words : str) -> int:
    NUMBER_PATTERN = r"^\d+$"

    while True:
        text = input(words).strip()
        if re.match(NUMBER_PATTERN, text):
            return int(text)

        print("숫자만 입력하세요:")


def print_mode():
    print("[모드 선택]")
    print("1. 사용자 입력(3 x 3)")
    print("2. data.json 분석")

def print_filter():
    print("#-------------------")
    print("#[1] 필터 입력")
    print("#-------------------")

def print_filter_kind(words : str):
    print(f"필터 {words} (3줄 입력, 공백 구분)")

def print_pattern():
    print("#-------------------")
    print("# [2] 패턴 입력")
    print("#-------------------")
    print("패턴 (3줄 입력, 공백 구분)")

def print_result(judgment : bool, scoreA : int , scoreB : int, t: float, result : str):
    print("#-------------------")
    if judgment :
        print("[3] MAC 결과")
    else:
        print("[3] MAC 결과 (판정 불가)")
    print("#-------------------")
    print(f"A 점수 {scoreA}")
    print(f"B 점수 {scoreB}")
    print(f"연산 시간(평균/10회): {t}")

    if judgment:
        print(f"판정: {result}")
    else:
        print(f"판정: 판정불가 (|A-B| < 1e-9)")


def print_pattern_analysis():
    print("#-------------------")
    print("#[2] 패턴 분석(라벨 정규화 적용)")
    print("#-------------------")

def print_pattern_score(title : str, cross_score : float, x_scroe : float, judgment : str, expected : str)->str:
    print(title)
    print(f"Cross 점수 : {cross_score}")
    print(f"X 점수 : {x_scroe}")
    print(f"판정: {judgment} | expected: {expected} | {'PASS' if check_judgment(judgment, expected) else 'FAIL'}")
    return judgment

def check_judgment(judgment : str, expected : str) -> bool:
    crosss = ["Cross", "cross", "+"]
    xs = ["x", "X"]

    judgment_result = ""
    expected_reuslt = ""

    if judgment in crosss:
        judgment_result = "Cross"

    if judgment in xs:
        judgment_result = "X"

    if expected in crosss:
        expected_result = "Cross"

    if expected in xs:
        expected_result = "X"

    if judgment_result == expected_result:
        return True

    return False

def print_alaylze_title(time5 : float, time13 : float, time25 : float):
    print("#-------------------")
    print("성능 분석(평균/10회)")
    print("#-------------------")
    print("크기  평균시간(ms)  연산횟수")
    print("--------------------")
    print(f"5x5 {time5:.10f}, 25")
    print(f"13x13 {time13:.10f}, 169")
    print(f"25x25 {time25:.10f}, 625")

def print_result_2(total_count : int, pass_count : int, fail_count : int):
    print("#-------------------")
    print("[4]결과 요약")
    print("#-------------------")
    print(f"총 테스트: {total_count}")
    print(f"통과 : {pass_count}")
    print(f"실패 : {fail_count}")

