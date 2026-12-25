# Last updated: 12/25/2026, 6:33:30 PM
class Solution(object):
    def flipLights(self, n, presses):
        """
        :type n: int
        :type presses: int
        :rtype: int
        """
        # Cycle repeats every 6 bulbs, so we only need up to 6 (or 3) bulbs
        m = min(n, 6)
        initial = tuple([1] * m)

        def btn1(state):
            # Flip all lights
            return tuple(1 - x for x in state)

        def btn2(state):
            # Flip even-labeled lights (1-indexed: 2, 4, 6 -> 0-indexed: 1, 3, 5)
            return tuple(1 - x if i % 2 == 1 else x for i, x in enumerate(state))

        def btn3(state):
            # Flip odd-labeled lights (1-indexed: 1, 3, 5 -> 0-indexed: 0, 2, 4)
            return tuple(1 - x if i % 2 == 0 else x for i, x in enumerate(state))

        def btn4(state):
            # Flip lights 3k + 1 (1-indexed: 1, 4 -> 0-indexed: 0, 3)
            return tuple(1 - x if i % 3 == 0 else x for i, x in enumerate(state))

        buttons = [btn1, btn2, btn3, btn4]
        states = {initial}

        # Since each state set has at most 8 states, this is O(presses) total
        for _ in range(presses):
            next_states = set()
            for state in states:
                for btn in buttons:
                    next_states.add(btn(state))
            states = next_states

        return len(states)