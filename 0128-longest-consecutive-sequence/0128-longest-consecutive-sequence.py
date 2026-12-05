class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        mx_cnt = 0

        for num in s:
            if num - 1 not in s:
                cnt = 1
                while num + cnt in s:
                    cnt += 1

                mx_cnt = max(mx_cnt, cnt)

        return mx_cnt