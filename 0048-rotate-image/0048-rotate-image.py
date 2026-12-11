class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        for i in range(len(matrix)):
            for j in range(i+1,len(matrix)):
                matrix[i][j],matrix[j][i] = matrix[j][i],matrix[i][j]

        for i in range(len(matrix)):
            for j in range(len(matrix[0])//2):
                matrix[i][j],matrix[i][len(matrix[0])-1-j] = matrix[i][len(matrix[0])-1-j],matrix[i][j]


        # for reversing we can use built-in function too
        ''' for row in matrix:
            row.reverse() '''


        
        