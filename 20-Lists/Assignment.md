# List Assignment

## 1. First and Last Item

**Problem statement:** Given a list of numbers, print its first and last items using indexing.

**Input:**
```text
5
12 7 19 4 25
```

**Output:**
```text
First: 12
Last: 25
```

**Your output:**

```python 

n = [12,7,19,4,25]
print(n[0])
print(n[4])

=>

12
25

 ```


## 2. Find an Item by Position

**Problem statement:** Given a list of colors and a position, print the color at that position. Positions start at 0.

**Input:**
```text
4
red blue green yellow
2
```

**Output:**
```text
green
```

**Your output:**

```python 

color = ["red","blue","green","yellow"]
print(color[2])

=>

green

 ```


## 3. Access from the End

**Problem statement:** Given a list of foods, print the second item from the end using a negative index.

**Input:**
```text
5
bread rice pasta soup salad
```

**Output:**
```text
soup
```

**Your output:**

```python 

food = ["bread","rice","pasta","soup","salad"]
print(food[-2])

=>

soup

 ```


## 4. Update a List Item

**Problem statement:** Given a list of scores, a position, and a new score, replace the item at that position and print the list.

**Input:**
```text
4
60 75 80 90
1
85
```

**Output:**
```text
[60, 85, 80, 90]
```

**Your output:**

```python 

n = [60,75,80,90]
n[1] = 85
print(n)

=>

[60, 85, 80, 90]

 ```


## 5. Get the First Three Items

**Problem statement:** Given a list of numbers, use slicing to print its first three items.

**Input:**
```text
6
3 6 9 12 15 18
```

**Output:**
```text
[3, 6, 9]
```

**Your output:**

```python 

numbers = [3,6,9,12,15,18]
print(numbers[:3])

=>

[3, 6, 9]

 ```


## 6. Get Items from the Middle to the End

**Problem statement:** Given a list of letters, use slicing to print items from index 2 through the end.

**Input:**
```text
5
a b c d e
```

**Output:**
```text
['c', 'd', 'e']
```

**Your output:**

```python 

chr = ["a","b","c","d","e"]
print(chr[2:])

=>

['c', 'd', 'e']

 ```


## 7. Pick Every Second Number

**Problem statement:** Given a list of numbers, use slicing with a step to print every second item, starting with the first.

**Input:**
```text
7
2 4 6 8 10 12 14
```

**Output:**
```text
[2, 6, 10, 14]
```

**Your output:**

```python 

numbers = [2,4,6,8,10,12,14]
print(numbers[::2])

=>

[2, 6, 10, 14]

 ```


## 8. Reverse a List with Slicing

**Problem statement:** Given a list of letters, use slicing to print the items in reverse order.

**Input:**
```text
5
p y t h o
```

**Output:**
```text
['o', 'h', 't', 'y', 'p']
```

**Your output:**

```python 

lest = ["p","y","t","h","o","n"]
print(lest[::-1])

=>

['n', 'o', 'h', 't', 'y', 'p']

 ```


## 9. Add a New Item

**Problem statement:** Given a list of numbers and one more number, add the new number to the end with `append()` and print the list.

**Input:**
```text
3
5 10 15
20
```

**Output:**
```text
[5, 10, 15, 20]
```

**Your output:**

```python 

numbers = [5,10,15]
numbers.append(20)
print(numbers)

=>

[5, 10, 15, 20]

 ```


## 10. Add Several Items

**Problem statement:** Given two lists of numbers, add all items from the second list to the first using `extend()`.

**Input:**
```text
3
1 2 3
2
4 5
```

**Output:**
```text
[1, 2, 3, 4, 5]
```

**Your output:**

```python 

numbers = [1,2,3]
numbers.extend([4,5])
print(numbers)

=>

[1, 2, 3, 4, 5]

 ```


## 11. Count a Value

**Problem statement:** Given a list of numbers and a target number, use `count()` to print how many times the target appears.

**Input:**
```text
6
4 2 4 7 4 9
4
```

**Output:**
```text
3
```

**Your output:**

```python 

numbers = [4, 2, 4, 7, 4, 9]
print(numbers.count(4))

=>

3

 ```


## 12. Sort Numbers

**Problem statement:** Given a list of numbers, use the `sort()` method to arrange them from smallest to largest.

**Input:**
```text
5
8 3 10 1 6
```

**Output:**
```text
[1, 3, 6, 8, 10]
```

**Your output:**

```python 

numbers = [8, 3, 10, 1, 6]
numbers.sort()
print(numbers)

=>

[1, 3, 6, 8, 10]

 ```


## 13. Read a Nested List

**Problem statement:** A nested list holds two rows of numbers. Print the number in the second row and first column.

**Input:**
```text
2 3
11 12 13
21 22 23
```

**Output:**
```text
21
```

**Your output:**

```python 

numbers = [[2,3],[11,12,13],[21,22,23]]
print(numbers[2][0])

=>

21

 ```


## 14. Sum Each Matrix Row

**Problem statement:** Given a 2 × 3 matrix, print the sum of each row on a separate line.

**Input:**
```text
2 3
1 2 3
4 5 6
```

**Output:**
```text
6
15
```

**Your output:**

```python 
matrix = [
    [1, 2, 3],
    [4, 5, 6]
]
for row in matrix:
    print(sum(row))


row = int(input("Enter Your Row => "))
col = int(input("Enter Your Col => "))
matrix = []
for i in range(row):
    lest = []
    for j in range(col):
        El = int(input("Enter Your EL => "))
        lest.append(El)
    matrix.append(lest)
for i in range(row):
    for j in range(col):
        print(matrix[i][j], end=" ")
    print()
for i in range(row):
    row_sum = 0
    for j in range(col):
        row_sum = row_sum + matrix[i][j]
    print("Row", i + 1, "ka sum => ", row_sum)

=>

6
15

 ```


## 15. Add Two Matrices

**Problem statement:** Given two 2 × 2 matrices, add numbers at matching row and column positions. Print the result matrix.

**Input:**
```text
2 2
1 2
3 4
5 6
7 8
```

**Output:**
```text
6 8
10 12
```

**Your output:**

```python 
a = [
    [1, 2],
    [3, 4]
]

b = [
    [5, 6],
    [7, 8]
]

for i in range(2):
    for j in range(2):
        print(a[i][j] + b[i][j], end=" ")
    print()

=>

6 8 
10 12 

 ```

