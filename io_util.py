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
