import numpy as np


class Solution(object):
    def permuteUnique(self, arr):
        n = len(arr)
        ans = []
        self.getperm(arr, 0, ans)

        # Ensure contiguous 2D array
        arr_2d = np.ascontiguousarray(ans).reshape(-1, n)

        # View each row as a single raw byte block so np.unique works without axis=0
        void_view = arr_2d.view(np.dtype((np.void, arr_2d.dtype.itemsize * n)))
        _, unique_indices = np.unique(void_view, return_index=True)

        unique_rows = arr_2d[unique_indices]
        return unique_rows.tolist()

    def getperm(self, arr, index, ans):
        if index == len(arr):
            ans.append(arr[:])
            return
        for i in range(index, len(arr)):
            arr[index], arr[i] = arr[i], arr[index]
            self.getperm(arr, index + 1, ans)
            arr[index], arr[i] = arr[i], arr[index]