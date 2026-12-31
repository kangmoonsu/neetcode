class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}  # 현재 윈도우 안의 각 문자 개수를 세는 딕셔너리
        res = 0     # 가장 긴 부분 문자열의 길이 (정답)
        l = 0       # 왼쪽 포인터
        maxf = 0    # 지금까지 본 문자 중 가장 많이 등장한 빈도수

        for r in range(len(s)):
            # 1. 오른쪽 포인터(r)의 문자를 딕셔너리에 추가 (창문 확장)
            count[s[r]] = 1 + count.get(s[r], 0)
            
            # 2. 가장 많이 나온 문자의 개수(maxf) 갱신
            maxf = max(maxf, count[s[r]])

            # 3. 바꿔야 할 글자 수 = (현재 창문 길이) - (최빈 문자 개수)
            # 이 값이 k보다 크면 유효하지 않으므로 왼쪽(l)에서 빼기 (창문 축소)
            while (r - l + 1) - maxf > k:
                count[s[l]] -= 1
                l += 1

            # 4. 유효한 창문 길이로 정답 갱신
            res = max(res, r - l + 1)

        return res