class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        mx_cnt = 0
        vowels = 'aeiou'
        cnt = 0

        for i in range(k):
            if s[i] in vowels:
                cnt += 1

        mx_cnt = cnt

        for i in range(k, len(s)):
            if s[i-k] in vowels:
                cnt -= 1

            if s[i] in vowels:
                cnt += 1

            mx_cnt = max(cnt, mx_cnt)

        return mx_cnt