# Last updated: 12/25/2026, 6:33:26 PM
class Solution(object):
    def makesquare(self, matchsticks):
        """
        :type matchsticks: List[int]
        :rtype: bool
        """
        total = sum(matchsticks)
        if len(matchsticks) < 4 or total % 4 != 0:
            return False

        target = total // 4
        # Largest first prunes dead branches much earlier
        matchsticks.sort(reverse=True)
        if matchsticks[0] > target:
            return False

        sides = [0] * 4

        def backtrack(index):
            if index == len(matchsticks):
                return True

            stick = matchsticks[index]
            for i in range(4):
                if sides[i] + stick > target:
                    continue
                # Skip duplicate side sums to avoid exploring identical states
                if i > 0 and sides[i] == sides[i - 1]:
                    continue

                sides[i] += stick
                if backtrack(index + 1):
                    return True
                sides[i] -= stick

            return False

        return backtrack(0)