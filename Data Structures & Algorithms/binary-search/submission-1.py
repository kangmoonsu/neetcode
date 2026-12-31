class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            # 중간 인덱스 계산
            m = (l + r) // 2 # 파이썬은 (l + r) // 2 해도 무방
            
            if nums[m] > target:
                r = m - 1  # 정답이 왼쪽에 있음 -> 오른쪽 절반 버리기
            elif nums[m] < target:
                l = m + 1  # 정답이 오른쪽에 있음 -> 왼쪽 절반 버리기
            else:
                return m   # 정답 발견!
                
        return -1