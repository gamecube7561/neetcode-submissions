class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        left = 0
        right = len(matrix)-1

        while left < right:
            offset = 0
            for i in range(right - left):
                tl = matrix[left][left+i]
                bl = matrix[right-i][left]
                br = matrix[right][right-i]
                tr = matrix[left+i][right]

                matrix[left][left+i] = bl
                matrix[right-i][left] = br
                matrix[right][right-i] = tr
                matrix[left+i][right] = tl

            left += 1
            right -= 1