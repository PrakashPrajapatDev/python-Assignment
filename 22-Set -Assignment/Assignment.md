# Sets in Python

## Problem 1 — Basic
**Problem Statement:** Create a set from the given numbers and print it. Duplicate values should appear only once.
**Input:** `4 2 4 7`
**Output:** `{2, 4, 7}` (any order)

**Your output:**

```python 
n = {4,2,4,7}
print(n)

=>

{2, 4, 7}

 ```


## Problem 2 — Basic
**Problem Statement:** Given a set and a value, print `True` if the value is in the set; otherwise print `False`.
**Input:**
```text
1 3 5 7
5
```
**Output:** `True`

**Your output:**

```python 
n = {1,3,5,7}
print(5 in n) 

=>

True

 ```


## Problem 3 — Basic
**Problem Statement:** Given a set and a value, add the value to the set and print the resulting set.
**Input:**
```text
2 4 6
8
```
**Output:** `{2, 4, 6, 8}` (any order)

**Your output:**

```python 
n = {2,4,6}
n.add(8)
print(n) 

=>

{8, 2, 4, 6}

 ```


## Problem 4 — Basic
**Problem Statement:** Given a set and a value, remove the value if it is present. Print the resulting set. The value is guaranteed to be present.
**Input:**
```text
10 20 30 40
20
```
**Output:** `{10, 30, 40}` (any order)

**Your output:**

```python 
n = {10,20,30,40}
n.remove(20)
print(n) 

=>

{40, 10, 30}

 ```


## Problem 5 — Basic
**Problem Statement:** Given a set, print the number of unique values in it.
**Input:** `red blue red green blue`
**Output:** `3`

**Your output:**

```python 
n = {"red","blue","red","green","blue"}
print(len(n))

=>

 3

 ```


## Problem 6 — Intermediate
**Problem Statement:** Given two sets, print their union: all values that appear in either set.
**Input:**
```text
1 2 3
3 4 5
```
**Output:** `{1, 2, 3, 4, 5}` (any order)

**Your output:**

```python 
a = {1,2,3}
b = {3,4,5}
print(a | b)

=>

{1, 2, 3, 4, 5}

 ```


## Problem 7 — Intermediate
**Problem Statement:** Given two sets, print their intersection: values that appear in both sets.
**Input:**
```text
2 4 6 8
1 2 3 4
```
**Output:** `{2, 4}` (any order)

**Your output:**

```python 
a = {2,4,6,8}
b = {1,2,3,4}
print(a & b)

=>

{2, 4}

 ```


## Problem 8 — Intermediate
**Problem Statement:** Given two sets, print the difference of the first set minus the second set.
**Input:**
```text
1 2 3 4
3 4 5
```
**Output:** `{1, 2}` (any order)

**Your output:**

```python 
a = {1,2,3,4}
b = {3,4,5}
print(a - b)

=>

{1, 2}

 ```


## Problem 9 — Intermediate
**Problem Statement:** Given two sets, print their symmetric difference: values that appear in exactly one of the sets.
**Input:**
```text
1 2 3 4
3 4 5 6
```
**Output:** `{1, 2, 5, 6}` (any order)

**Your output:**

```python 
a = {1,2,3,4}
b = {3,4,5,6}
print(a ^ b)

=>

{1, 2, 5, 6}

 ```


## Problem 10 — Intermediate
**Problem Statement:** Given a set and a list of values to remove, discard each value if present. Print the remaining set. Missing values must not cause an error.
**Input:**
```text
5 10 15 20
10 25
```
**Output:** `{5, 15, 20}` (any order)

**Your output:**

```python 
a = {5,10,15,20}
a.discard(10)
a.discard(25)
print(a)

=>

{5, 15, 20}

 ```


## Problem 11 — Hard
**Problem Statement:** Given two sets of student IDs, print the number of IDs that are in both sets.
**Input:**
```text
101 102 103 104 105
103 104 105 106
```
**Output:** `3`

**Your output:**

```python 
a = {101,102,103,104,105}
b = {103,104,105,106}
print(len(a & b))

=>

3

 ```


## Problem 12 — Hard
**Problem Statement:** Given two sets, print the values that are in the first set but not the second, followed by the values in the second set but not the first. Print each set on its own line.
**Input:**
```text
1 2 3 4
3 4 5 6
```
**Output:**
```text
{1, 2} (any order)
{5, 6} (any order)
```

**Your output:**

```python 
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a - b)
print(b - a)

=>

{1, 2}
{5, 6}

 ```


## Problem 13 — Hard
**Problem Statement:** Given two groups of participants, print the number of unique participants who appear in either group.
**Input:**
```text
Asha Ben Dev
Ben Cara Dev Eli
```
**Output:** `5`

**Your output:**

```python 
group1 = {"Asha", "Ben", "Dev"}
group2 = {"Ben", "Cara", "Dev", "Eli"}
print(len(group1 | group2))

=>

5

 ```


## Problem 14 — Hard
**Problem Statement:** Given a set of required skills and a set of a candidate's skills, print the missing required skills. Print an empty set if none are missing.
**Input:**
```text
Python SQL Git
Python Git HTML
```
**Output:** `{'SQL'}`

**Your output:**

```python 
a = {"Python", "SQL", "Git"}
b = {"Python", "Git", "HTML"}
print(a - b)

=>

{'SQL'}

 ```


## Problem 15 — Hard
**Problem Statement:** Given three sets, print the values that appear in exactly two of the sets. Each input set contains unique values.
**Input:**
```text
1 2 3 4
2 3 5
3 4 6
```
**Output:** `{2, 4}` (any order)

**Your output:**

```python 
a = {1, 2, 3, 4}
b = {2, 3, 5}
c = {3, 4, 6}
result = (a & b) | (b & c) | (a & c)
result = result - (a & b & c)
print(result)

=>

{2, 4}

 ```