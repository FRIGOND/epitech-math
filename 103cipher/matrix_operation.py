from math import ceil, sqrt
import sys

def matrix_smallest_square_str(txt):
    lenght = len(txt)
    lenght_x_y = ceil(sqrt(lenght))
    matrix = [[0] * lenght_x_y for i in range(lenght_x_y)]
    for i in range(lenght):
        matrix[i // lenght_x_y][i % lenght_x_y] = ord(txt[i])
    return matrix

def matrix_n_column_str(txt, n, choose):
    if (n == 0):
        sys.stderr.write("Impossible with n = 0 to create the matrix with 0 element per line\n")
        sys.exit(84)
    lenght = len(txt)
    lenght_y = ceil(lenght / n)
    matrix = [[0] * n for i in range(lenght_y)]
    for i in range(lenght):
        if choose == 0:
            matrix[i // n][i % n] = ord(txt[i])
        if choose == 1:
            matrix[i // n][i % n] = (int)(txt[i])
    return matrix

def multiplies_matrix(matrix1, matrix2):
    matrix1_ligne = len(matrix1)
    matrix1_colonne = len(matrix1[0])
    matrix2_ligne = len(matrix2)
    matrix2_colonne = len(matrix2[0])
    if (matrix1_colonne != matrix2_ligne):
        sys.stderr.write("Impossible to multiplies matrix\n")
        sys.exit(84)
    matrix_final = [[0 for i in range(matrix2_colonne)] for i in range(matrix1_ligne)]
    for ligne in range(matrix1_ligne):
        for colonne in range(matrix2_colonne):
            for k in range(matrix1_colonne):
                matrix_final[ligne][colonne] += matrix1[ligne][k] * matrix2[k][colonne]
    return matrix_final

def transpose_matrix(matrix):
    matrix_line = len(matrix[0])
    matrix_column = len(matrix)
    matrix_final = [[0] * matrix_column for i in range(matrix_line)]
    for colonne in range(matrix_column):
        for ligne in range(matrix_line):
            matrix_final[ligne][colonne] = matrix[colonne][ligne]
    return matrix_final

def determinant_2x2_matrix(matrix):
    return ((matrix[0][0] * matrix[1][1]) - (matrix[0][1] * matrix[1][0]))

def division_all_element_matrix(matrix, div):
    for column in range(len(matrix)):
        for line in range(len(matrix[0])):
            matrix[column][line] = matrix[column][line] / div

def matrix_inverse(matrix):
    det = determinant_2x2_matrix(matrix)
    if det == 0:
        sys.stderr.write("Impossible because det = 0\n")
        sys.exit(84)
    matrix_inverse_final = [[matrix[1][1], -matrix[0][1]], [-matrix[1][0], matrix[0][0]]]
    division_all_element_matrix(matrix_inverse_final, det)
    return matrix_inverse_final

def cofactor(matrix, i, j):
    matrix_2x2 = [[0] * 2 for i in range(2)]
    i1 = i2 = 0
    for column in range(len(matrix)):
        if column == i:
            continue
        for line in range(len(matrix[0])):
            if line == j:
                continue
            if i1 == 2:
                i2+=1
                i1=0
            matrix_2x2[i2][i1] = matrix[column][line]
            i1+=1
    det = determinant_2x2_matrix(matrix_2x2)
    det *= (-1) ** (i + j)
    return det

def determinant_3x3_matrix(matrix):
    A11=cofactor(matrix, 0, 0)
    A12=cofactor(matrix, 0, 1)
    A13=cofactor(matrix, 0, 2)
    final = matrix[0][0] * A11 + matrix[0][1] * A12 + matrix[0][2] * A13
    return final

def inverse_3x3_matrix(matrix):
    final_matrix=[[0] * 3 for i in range(3)]
    for column in range(3):
        for line in range(3):
            final_matrix[line][column] = cofactor(matrix, column, line)
    det = determinant_3x3_matrix(matrix)
    if det == 0:
        sys.stderr.write("Impossible because det = 0\n")
        sys.exit(84)
    division_all_element_matrix(final_matrix, det)
    return final_matrix