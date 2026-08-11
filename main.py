from io_util import * 
from core import *
from data_file import *
import copy

def run():
    print_mode()

    num = input_number("선택")

    if num == 1:
        mode_user()
    elif num == 2:
        mode_file()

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

    scoreA, elapsedA = mac(pattern, filterA)    
    scoreB, elapsedB = mac(pattern, filterB)

    score = scoreA - scoreB
    judgment = abs(score) > EPSILON 

    print_result(judgment, scoreA, scoreB, elapsedA, "B" if score < 0 else "A")

def mode_file():
    data = load_file()
    filters = data["filters"]

    filter_5 = copy.deepcopy(filters["size_5"])
    filter_13 = copy.deepcopy(filters["size_13"])
    filter_25 = copy.deepcopy(filters["size_25"])

    input_5_1 = copy.deepcopy(data["patterns"]["size_5_1"]["input"])
    input_5_1e = copy.deepcopy(data["patterns"]["size_5_1"]["expected"])

    input_5_2 = copy.deepcopy(data["patterns"]["size_5_2"]["input"])
    input_5_2e = copy.deepcopy(data["patterns"]["size_5_2"]["expected"])

    input_13_1 = copy.deepcopy(data["patterns"]["size_13_1"]["input"])
    input_13_1e = copy.deepcopy(data["patterns"]["size_13_1"]["expected"])

    input_13_2 = copy.deepcopy(data["patterns"]["size_13_2"]["input"])
    input_13_2e = copy.deepcopy(data["patterns"]["size_13_2"]["expected"])

    input_25_1 = copy.deepcopy(data["patterns"]["size_25_1"]["input"])
    input_25_1e = copy.deepcopy(data["patterns"]["size_25_1"]["expected"])

    input_25_2 = copy.deepcopy(data["patterns"]["size_25_2"]["input"])
    input_25_2e = copy.deepcopy(data["patterns"]["size_25_2"]["expected"])

    score_5_1_cross , elapsed5_1_c = mac(input_5_1, filter_5["cross"])
    score_5_2_cross , elapsed5_2_c = mac(input_5_2, filter_5["cross"])
    score_13_1_cross, elapsed13_1_c = mac(input_13_1, filter_13["cross"])
    score_13_2_cross, elapsed13_2_c = mac(input_13_2, filter_13["cross"])
    score_25_1_cross, elapsed25_1_c = mac(input_25_1, filter_25["cross"])
    score_25_2_cross, elapsed25_2_c = mac(input_25_2, filter_25["cross"])

    score_5_1_x , _ = mac(input_5_1, filter_5["x"])
    score_5_2_x , _ = mac(input_5_2, filter_5["x"])
    score_13_1_x, _ = mac(input_13_1, filter_13["x"])
    score_13_2_x, _ = mac(input_13_2, filter_13["x"])
    score_25_1_x, _ = mac(input_25_1, filter_25["x"])
    score_25_2_x, _ = mac(input_25_2, filter_25["x"])

    print_pattern_analysis()
    judgments = []
    judgments.append(print_pattern_score("size_5_1", score_5_1_cross, score_5_1_x, check_judgment(score_5_1_cross, score_5_1_x), change_words(input_5_1e)))
    print()
    judgments.append(print_pattern_score("size_5_2", score_5_2_cross, score_5_2_x, check_judgment(score_5_2_cross, score_5_2_x), change_words(input_5_2e)))
    print()
    judgments.append(print_pattern_score("size_13_1", score_13_1_cross, score_13_1_x, check_judgment(score_13_1_cross, score_13_1_x), change_words(input_13_1e)))
    print()
    judgments.append(print_pattern_score("size_13_2", score_13_2_cross, score_13_2_x, check_judgment(score_13_2_cross, score_13_2_x), change_words(input_13_2e)))
    print()
    judgments.append(print_pattern_score("size_25_1", score_25_1_cross, score_25_1_x, check_judgment(score_25_1_cross, score_25_1_x), change_words(input_25_1e)))
    print()
    judgments.append(print_pattern_score("size_25_2", score_25_2_cross, score_25_2_x, check_judgment(score_25_2_cross, score_25_2_x), change_words(input_25_2e)))

    print()
    print_alaylze_title(elapsed5_1_c, elapsed13_1_c, elapsed25_1_c)
    print()

    fail_cnt = sum(1 for x in judgments if x == "UNDECIDED")
    print_result_2(len(judgments), len(judgments) - fail_cnt, fail_cnt)

def check_judgment(cross_score : float, x_score : float) -> str:
    if abs(cross_score - x_score) < EPSILON:
        return "UNDECIDED"

    if cross_score > x_score:
        return "Cross"
    else:
        return "X"

def change_words(words : str) -> str:
    crosss = ["Cross", "cross", "+"]
    xs = ["x", "X"]

    if words in crosss:
        return "Cross"

    if words in xs:
        return "X"

def set_matrix(result : list) -> None:
    for i in range(3):
            result.append(input_numbers(""))

def main():
    run()

if __name__ == "__main__":
    main()