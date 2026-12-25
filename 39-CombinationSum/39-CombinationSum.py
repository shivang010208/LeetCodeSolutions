# Last updated: 12/25/2026, 6:34:02 PM
class Solution(object):
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        final = []
        arr = sorted(candidates)

        def backtrack(index, remaining, ans):
            if remaining == 0:
                final.append(list(ans))
                return

            for i in range(index, len(arr)):
                adder = arr[i]
                if adder > remaining:
                    break
                ans.append(adder)
                backtrack(i, remaining - adder, ans)
                ans.pop()

        backtrack(0, target, [])
        return final