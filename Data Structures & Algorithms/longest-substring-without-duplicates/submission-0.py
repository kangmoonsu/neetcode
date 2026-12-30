class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        a = []
        cnt = 0

        for t in s:
            if t in a:
                # 1. 중복된 문자(t)의 위치를 찾아서, 그 다음 문자부터 남깁니다.
                idx = a.index(t)
                a = a[idx + 1:]

            # 2. 이제 중복이 없으므로 새 문자 t를 무조건 추가합니다.
            a.append(t)

            # 3. 현재 연속된 길이(len(a))와 기존 최댓값(cnt) 중 큰 값으로 갱신!
            cnt = max(cnt, len(a))

        return cnt