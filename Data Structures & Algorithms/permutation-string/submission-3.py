class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        if n1 > n2:
            return False
        
        s1_count = [0] * 26
        window_count = [0] * 26
        
        # s1 빈도수만 먼저 세기
        for c in s1:
            s1_count[ord(c) - ord('a')] += 1
            
        # s2를 처음부터 끝까지 한 번만 돌기
        for i in range(n2):
            # 1. 오른쪽 글자 추가
            window_count[ord(s2[i]) - ord('a')] += 1
            
            # 2. 창문 크기(n1)를 초과했으면 왼쪽 글자 제거
            if i >= n1:
                window_count[ord(s2[i - n1]) - ord('a')] -= 1
                
            # 3. 비교 (딱 한 곳!)
            if s1_count == window_count:
                return True
                
        return False