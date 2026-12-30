# 문제: https://school.programmers.co.kr/learn/courses/30/lessons/250125
# 접근: 상하좌우 좌표를 만들고, 범위 안이면서 색이 같은 칸을 센다
# 복잡도: 시간 O(1), 보조 공간 O(1)  (입력 board를 포함하면 O(n^2))

def solution(board, h, w):
    # 변수 n = board의 길이 저장
    n = len(board)
    # 2. 같은 색으로 색칠된 칸의 개수를 저장할 변수 count를 만들고 0을 저장
    count = 0
    # 3. dh, dw 저장
    dh, dw = [0, 1, -1, 0], [1, 0, 0, -1]
    # 4. 반복문
    for i in range(4) :
        # 4-1. h와 w 이동
        h_check = h + dh[i]
        w_check = w + dw[i]
        # 4-2. h, w 범위 확인
        if 0 <= h_check < n and 0 <= w_check < n :
            if board[h][w] == board[h_check][w_check] :
                count += 1
        
    return count
