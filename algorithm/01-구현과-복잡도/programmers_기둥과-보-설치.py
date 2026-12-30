# 문제: https://school.programmers.co.kr/learn/courses/30/lessons/60061
# 접근: 설치는 조건을 확인해 추가하고, 삭제는 지워 본 뒤 남은 조각이 모두 서 있을 수 있는지 검사한다
# 복잡도: 시간 O(m^3)  (m = len(build_frame), 삭제 한 번에 O(m^2))

"""
기둥 조건
기둥-1 : 바닥위에 있거나
기둥-2 : 보의 한쪽 끝 부분 위에 있거나
기둥-3 : 다른 기둥 위에 있거나
보 조건
보-1 : 한쪽 끝 부분이 기둥 위에 있거나
보-2 : 양쪽 끝부분이 다른 보와 동시에 연결되어있거나

구현 순서
0. n*n 배열 선언
1. build_frame을 반복문에 넣어 따라가며 하나씩 조건 검사 후 answer에 입력
1-1 설치인지 삭제인지
1-2 기둥인지 보인지
1-3 벽면을 벗어나게는 안됨 바닥에는 보가 안됨

2. answer을 정렬 후 반환
"""

def is_valid(x, y, a, answer):
    # 이 조각이 지금 서 있을 수 있으면 True, 아니면 False
    answer.remove([x, y, a])  # 현재 조각을 제거하고 나머지 구조물이 유효한지 확인
    for x1, y1, a1 in answer:
        if a1 == 0:  # 기둥
            if not (y1 == 0 or [x1, y1 - 1, 0] in answer or [x1 - 1, y1, 1] in answer or [x1, y1, 1] in answer):
                answer.append([x, y, a])  # 원래대로 복원
                return False
        else:  # 보
            if not ([x1, y1-1, 0] in answer or [x1+1, y1-1, 0] in answer or ([x1-1, y1, 1] in answer and [x1+1, y1, 1] in answer)) :
                answer.append([x, y, a])  # 원래대로 복원
                return False
    answer.append([x, y, a])  # 원래대로 복원
    return True


def solution(n, build_frame):
    answer = []
    for frame in build_frame:
        # x, y 좌표 설정
        x, y, a, b = frame
        
        if b : # 설치인 경우
            if a==0 : # 기둥 설치
                if (y==0) or [x,y,1] in answer or [x-1, y, 1] in answer or  [x, y-1, 0] in answer :
                    
                    answer.append([x,y,a])
            else :    # 보 설치
                if [x, y-1, 0] in answer or [x+1, y-1, 0] in answer or ([x-1, y, 1] in answer and [x+1, y, 1] in answer) : answer.append([x,y,a])
                
                
        else :        # 삭제인 경우 : 루프 돌면서 삭제
            if is_valid(x, y, a, answer) : answer.remove([x, y, a])

    answer.sort()
    
    return answer
