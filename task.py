from random import randint;

#1
arr = [i + 1 for i in range(10)]
arr.sort(reverse = True)
print(arr)

print()




#2
row = int(input('количество строк'))
column = int(input('количество столбцов'))
matrix = [
    [randint(10, 99) for i in range(column)] for i in range(row)
]

#минимальное число
min_value_array = []
for i in matrix:
    for j in i:
        min_value_array.append(j)
###


#вывод матрицы
for i in matrix:
    for j in i:
        print(j, end=' ')
    print()
print()

#вывод минимального числа
print(f'мин число: {min(min_value_array)}')
print()
#вывод 2 строки & 2 стобца
print(f'2 строка: {matrix[1]}')

print()
print('2 столбец:')
for i in matrix:
    print(i[1])


print()

#3
length = int(input('кол-во элементов массива'))
array = [int(input()) for i in range(length)]
print(array)


first_zero = False
is_two_zero = False

for i in array:
    if first_zero == True:
        if i == 0:
            is_two_zero = True
            break
        else:
            first_zero = False

    if i == 0:
        first_zero = True

print(is_two_zero)
print()



#4
elements = int(input('длина массива'))
three_count = 0
even_numbers = 0
even_numbers_count = 0

arraychik = [randint(10,99) for i in range(elements)]

for i in arraychik:
    if i % 3 == 0:
        three_count += 1
for i in arraychik:
    if i % 2 == 0:
        even_numbers += i
        even_numbers_count += 1
print(arraychik)
print()
print(f'кол-во чисел, которые делятся на 3: {three_count}')
print(f'среднее арифметическое чётных чисел: {even_numbers / even_numbers_count}')
