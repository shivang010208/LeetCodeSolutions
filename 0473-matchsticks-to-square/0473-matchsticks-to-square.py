class Solution(object):
    def makesquare(self, matchsticks):
        """
        :type matchsticks: List[int]
        :rtype: bool
        """
        n = len(matchsticks)
        total = sum(matchsticks)
        if n < 4 or total % 4 != 0:
            return False

        target = total // 4
        matchsticks.sort(reverse=True)
        if matchsticks[0] > target:
            return False

        # Step 1: Find all valid combinations (stored as bitmasks) summing to target
        valid_masks = []

        def find_combos(index, current_sum, mask):
            if current_sum == target:
                valid_masks.append(mask)
                return
            for i in range(index, n):
                if current_sum + matchsticks[i] <= target:
                    find_combos(i + 1, current_sum + matchsticks[i], mask | (1 << i))

        find_combos(0, 0, 0)

        # Deduplicate masks in case different index paths don't matter
        all_used = (1 << n) - 1
        m = len(valid_masks)

        # Step 2: 4Sum-style search to pick 4 non-overlapping masks covering all sticks
        def pick_four(start, picked, used_mask):
            if picked == 4:
                return used_mask == all_used

            for i in range(start, m):
                cand = valid_masks[i]
                # Skip if any stick in cand is already used
                if used_mask & cand:
                    continue
                if pick_four(i + 1, picked + 1, used_mask | cand):
                    return True
            return False

        return pick_four(0, 0, 0)