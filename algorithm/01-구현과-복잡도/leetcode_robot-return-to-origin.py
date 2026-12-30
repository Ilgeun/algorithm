# 문제: https://leetcode.com/problems/robot-return-to-origin/
# 접근: 상하 이동과 좌우 이동의 차이를 따로 세고, 둘 다 0인지 확인한다
# 복잡도: 시간 O(n), 공간 O(1)  (n = len(moves))

class Solution:
    def judgeCircle(self, moves: str) -> bool:
        UD = moves.count("U") - moves.count("D")
        LR = moves.count("L") - moves.count("R")
        if UD == 0 and LR == 0 : return True
        return False
