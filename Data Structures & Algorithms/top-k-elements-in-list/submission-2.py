class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)

        
        sorted_keys = sorted(count, key=count.get, reverse=True)

        # 3. 앞에서부터 k개 반환
        return sorted_keys[:k]