# 문제: https://school.programmers.co.kr/learn/courses/30/lessons/87390
# 접근: 배열을 만들지 않고, 1차원 index에서 row, col을 구해 필요한 값만 계산한다
# 복잡도: 시간 O(len), 공간 O(len), 반환값을 뺀 보조 공간 O(1)  (len = right - left + 1)

"""
2차원 배열을 다 선언하기엔 시간 + 공간 복잡도가 부족함 
분명 규칙이 있음

n = 3 일때

1 2 3
2 2 3
3 3 3

[1 2 [3 2 2 3] 3 3 3] -> [3 2 2 3]
그럼 반대로 1차원 배열의 index가 주어졌을때 2차원 배열의 col, row가 주어지지 않을까
1차원 index = n * row + col
row = i // n, col = i % n
"""

def solution(n, left, right):
    answer = []
    for i in range(left, right+1) :
        row, col = i // n, i % n
        answer.append(max(row,col) + 1)
        
    return answer
