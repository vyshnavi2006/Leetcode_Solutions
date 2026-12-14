
class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:

        n = len(bloomDay)

        if m * k > n:
            return -1

        def possible(day):
            count = 0
            bouquets = 0

            for i in range(n):
                if bloomDay[i] <= day:
                    count += 1

                    if count == k:
                        bouquets += 1
                        count = 0
                else:
                    count = 0

            return bouquets >= m

        low = min(bloomDay)
        high = max(bloomDay)

        ans = -1

        while low <= high:
            mid = (low + high) // 2

            if possible(mid):
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans
