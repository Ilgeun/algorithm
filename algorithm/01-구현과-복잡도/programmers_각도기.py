# 문제: https://school.programmers.co.kr/learn/courses/30/lessons/120829
# 접근: 경계값(90, 180)을 기준으로 작은 구간부터 차례로 판별
# 복잡도: 시간 O(1), 공간 O(1)

def solution(angle):
    if angle < 90   : return 1
    if angle == 90  : return 2
    if angle < 180  : return 3
    if angle == 180 : return 4
