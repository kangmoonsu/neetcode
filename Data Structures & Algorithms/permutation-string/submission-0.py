class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        
        if n1 > n2:
            return False
        
        # 2. 알파벳 26개('a'~'z')의 개수를 저장할 배열 초기화
        s1_count = [0] * 26
        window_count = [0] * 26
        
        # 3. s1과 s2의 첫 번째 윈도우(길이 n1) 빈도수 세기
        for i in range(n1):
            s1_count[ord(s1[i]) - ord('a')] += 1
            window_count[ord(s2[i]) - ord('a')] += 1
            
        # 첫 번째 윈도우가 바로 일치하는 경우
        if s1_count == window_count:
            return True
        
        # 4. 윈도우를 한 칸씩 오른쪽으로 이동
        for i in range(n1, n2):
            # 새로 들어오는 오른쪽 문자 추가
            window_count[ord(s2[i]) - ord('a')] += 1
            # 빠져나가는 왼쪽 문자 제거
            window_count[ord(s2[i - n1]) - ord('a')] -= 1
            
            # 두 빈도수 배열이 완전히 같은지 비교
            if s1_count == window_count:
                return True
                
        return False