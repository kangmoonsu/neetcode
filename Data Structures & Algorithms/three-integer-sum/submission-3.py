class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Input: nums = [-1,0,1,2,-1,-4]
        ans = []
        nums.sort()  # 1. 정렬

        for i, a in enumerate(nums):
            
            if a > 0:
                break

            # 2. 첫 번째 숫자(a) 중복 방지
            if i > 0 and a == nums[i - 1]:
                continue

            # 3. Two Sum II와 동일한 투 포인터
            l, r = i + 1, len(nums) - 1
            while l < r:
                three_sum = nums[i] + nums[l] + nums[r]
                if three_sum > 0:
                    r -= 1
                elif three_sum < 0:
                    l += 1
                else:
                    ans.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1

                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

        return ans