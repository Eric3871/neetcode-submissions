class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        self.quickSortHelper(points, 0, len(points) - 1)
        answer = []
        for i in range(k):
            answer.append(points[i])
        return answer
        
    def quickSortHelper(self, points, start, end):
        if end - start + 1 <= 1:
            return
            
        pivot = points[end]
        left = start

        for i in range(start, end):
            x = points[i][0]
            y = points[i][1]
            pivotX = pivot[0]
            pivotY = pivot[1]
            if math.sqrt(math.pow(x, 2) + math.pow(y, 2)) < math.sqrt(math.pow(pivotX, 2) + math.pow(pivotY, 2)):
                tmp = points[left]
                points[left] = points[i]
                points[i] = tmp
                left += 1

        points[end] = points[left]
        points[left] = pivot

        self.quickSortHelper(points, start, left - 1)
        self.quickSortHelper(points, left + 1, end)

        