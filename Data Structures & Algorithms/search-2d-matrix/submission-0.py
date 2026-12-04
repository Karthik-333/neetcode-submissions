class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row=len(matrix)
        col=len(matrix[0])
        l=0
        h=(row*col)-1
        while l<=h:
            mid=l+(h-l)//2
            r=mid//col
            c=mid%col
            if target>matrix[r][c]:
                l=mid+1
            elif target<matrix[r][c]:
                h=mid-1
            else:
                return True
        return False                