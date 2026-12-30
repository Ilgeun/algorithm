# 문제: https://leetcode.com/problems/remove-element/
# 접근: val이 아닌 값을 새 리스트에 모은 뒤 원본 앞부분에 덮어쓴다
# 복잡도: 시간 O(n), 공간 O(n)  (n = len(nums))

class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        newNums = [i for i in nums if i != val]
        n = len(newNums)
        nums[:n] = newNums
        return n
