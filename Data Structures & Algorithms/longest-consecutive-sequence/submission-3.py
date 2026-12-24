class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
            
        sort = sorted(nums)
        count = 1
        max_count = 1
        
        for i in range(len(sort) - 1):
            if sort[i] == sort[i + 1]:
                continue  # 중복된 숫자는 무시하고 넘어감
            elif sort[i] + 1 == sort[i + 1]:
                count += 1
                max_count = max(max_count, count)
            else:
                count = 1  # 연속이 끊겼으므로 1로 초기화
                
        return max_count