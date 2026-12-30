class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = set()
        nums.sort()

        for i, a in enumerate(nums):
            if a > 0:
                break

            l, r = i + 1, len(nums) - 1
            while l < r:
                three_sum = nums[i] + nums[l] + nums[r]
                if three_sum > 0:
                    r -= 1
                elif three_sum < 0:
                    l += 1
                else:
                    ans.add((nums[i], nums[l], nums[r])) 
                    l += 1
                    r -= 1

        return [list(t) for t in ans] 