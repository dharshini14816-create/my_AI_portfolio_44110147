# AI-Assisted Coding and Debugging

## Objective
To understand how Generative AI can assist in writing Python code, identifying errors, and debugging programs.

## Coding Task
Write a Python program to calculate the average of numbers in a list.

## 1. Initial Code (With Bug)

```python
numbers = [10, 20, 30, 40, 50]

total = 0

for i in range(len(numbers)):
    total = total + numbers[i]

average = total / len(numbers)

print("Average:", average)
```

## 2. Bug Identified

The variable `number` was used instead of `numbers` in the average calculation.

This causes a NameError because the variable `number` is not defined.

## 3. Corrected Code

```python
numbers = [10, 20, 30, 40, 50]

total = 0

for i in range(len(numbers)):
    total = total + numbers[i]

average = total / len(numbers)

print("Average:", average)
```

## 4. Expected Output

```text
Average: 30.0
```

## 5. Learning Outcome

- Learned how AI can assist with Python programming.
- Understood how to identify a variable naming error.
- Learned how to correct a NameError.
- Understood the importance of testing code after debugging.

## Conclusion

AI-assisted coding can help beginners understand programming errors and improve their debugging skills. However, generated code must always be checked and tested.
