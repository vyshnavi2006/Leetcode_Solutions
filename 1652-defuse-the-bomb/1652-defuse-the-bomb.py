class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        ans = []
        n = len(code)
        if k==0:
            return [0]*len(code)
        arr = code*(abs(k)//len(code)+2)
        for i in range(len(code)):
            if k>0:
                ans.append(sum(arr[i+1:i+k+1]))
            else:
                ans.append(sum(arr[i+n+k:i+n]))
        return ans

        