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

    print_pattern()
    pattern = []
    set_matrix(pattern)

def set_matrix(result : list) -> None:
    for i in range(3):
            result.append(input_numbers(""))

def main():
    run()

if __name__ == "__main__":
    main()