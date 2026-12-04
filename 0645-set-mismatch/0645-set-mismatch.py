class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        lst = []
        fre = Counter(nums)
        for x,cnt in fre.items():
            if cnt>1:
                lst.append(x)
                break
        s = list(set(nums))
        n = len(nums)
        exp = n*(n+1)//2
        act = sum(s)
        lst.append(exp-act)
        return lst
        