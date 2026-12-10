class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        start, end= 0, len(matrix) - 1
        while start <= end:
            middle = (start + end) // 2
            startTwo, endTwo = 0, len(matrix[middle]) - 1
            while startTwo <= endTwo:
                middleTwo = (startTwo + endTwo) // 2
                if target > matrix[middle][middleTwo]:
                    startTwo = middleTwo + 1
                elif target < matrix[middle][middleTwo]:
                    endTwo = middleTwo - 1
                else:
                    return True
            if target < matrix[middle][0]:
                end = middle - 1
            else:
                start = middle + 1

        return False 
        