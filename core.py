from io_util import *
from perf import *

# --------------------------------------------
# [설정] 상수 정의
# --------------------------------------------

EPSILON = 1e-9                  #동점 판정 허용 오차
REPEAT_COUNT = 10               #성능 측정 반복 횟수
DATA_FILE = "data.json"         #json 파일경로

LABEL_CROSS = "Cross"           #십자가 표준 라벨
LABEL_X = "X"                   #엑스 표준 라벨
LABEL_UNDECIDED = "UNDECIDED"   #판정 불가

PERF_SIZES = [3, 5, 13, 25]     #성능 측정 크기 목록

def mac(pattern, filter_grid):
    n = len(pattern)

    start = get_time()
    for _ in range(REPEAT_COUNT):
        total = 0.0
        for i in range(n):
            for j in range(n):
                total += pattern[i][j] * filter_grid[i][j]
    end = get_time()
                
    return total, end - start


