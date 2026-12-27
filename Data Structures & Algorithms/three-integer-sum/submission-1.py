class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = set()
        nums.sort()

        for i, a in enumerate(nums):
            if a > 0:
                break

            l, r = i + 1, len(nums) - 1
            while l < r:
                three_sum = a + nums[l] + nums[r]
                if three_sum > 0:
                    r -= 1
                elif three_sum < 0:
                    l += 1
                else:
                    ans.add((a, nums[l], nums[r]))  # 튜플로 추가 (자동 중복 제거)
                    l += 1
                    r -= 1

        return [list(t) for t in ans]  # 다시 리스트로 변환해서 반환