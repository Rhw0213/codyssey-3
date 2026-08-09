from io_util import * 

def run():
    print_mode()

    num = input_number("선택")

    if num == 1:
        mode_user()

def mode_user():
    print_filter()

    print_filter_kind("A")
    filterA = []
    set_matrix(filterA)

    print_filter_kind("B")
    filterB = []
    set_matrix(filterB)    

def set_matrix(result : list) -> None:
    for i in range(3):
        for j in range(3):
            result[i][j] = input_numbers("필터 A (3줄 입력, 공백 구분)")[j]

def input_3X3():


def main():
    print(input_number("숫자를 입력하세요 : "))


if __name__ == "__main__":
    main()