# 문제: https://leetcode.com/problems/two-sum/

# 풀이 1: 서로 다른 두 위치의 모든 조합을 확인한다 (완전탐색)
# 복잡도: 시간 O(n^2)  (n = len(nums))
#
#     n = len(nums)
#     for i in range(n-1):
#         for j in range(i+1, n) :
#             if nums[i] + nums[j] == target : return [i,j]

# 풀이 2: 앞에서 본 값과 위치를 딕셔너리에 저장하고, 짝이 있는지 확인한다
# 복잡도: 시간 O(n), 공간 O(n)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seem = {}
        for i in range(len(nums)) :
            if target - nums[i] in seem : return [seem[target-nums[i]], i]
            seem[nums[i]] = i
