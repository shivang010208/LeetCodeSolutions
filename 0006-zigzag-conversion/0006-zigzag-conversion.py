class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """

        if numRows == 1 or numRows >= len(s):
            return s

        arr = [[""] * len(s) for _ in range(numRows)]

        row = 0
        col = 0
        direction = 1  # 1 = down, -1 = up

        for ch in s:
            arr[row][col] = ch

            if row == numRows - 1:
                direction = -1
            elif row == 0:
                direction = 1

            if direction == 1:
                row += 1
            else:
                row -= 1
                col += 1

        result = ""

        for i in range(numRows):
            for j in range(len(s)):
                if arr[i][j] != "":
                    result += arr[i][j]

        return result