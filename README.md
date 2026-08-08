# Python OOP Projects

## Project 1: Counter (Countdown)

### Overview

The **Counter** class represents a basic counter whose value can be increased or decreased either by one or by a given number.

This project covers fundamental OOP concepts such as:

- Class and Object Creation
- Instance Variables
- Methods
- Encapsulation

---

### Operations

| Method | Purpose |
|---|---|
| `incr()` | Adds 1 to the current value |
| `decr()` | Subtracts 1 from the current value |
| `incrby(n)` | Adds `n` to the current value |
| `decrby(n)` | Subtracts `n` from the current value |

---

### Concepts Covered

- Classes
- Objects
- Constructors
- Instance Variables
- Instance Methods
- Basic OOP Principles

---

## Project 2: Triangle and Points

### Overview

The **Triangle** class maintains a collection of points representing a triangle. It provides functionality to add points, determine the perimeter, and compare triangles based on their points.

The project also demonstrates how Python allows custom behavior for operators through **magic methods**.

---

### Features

- Add coordinate points to a triangle
- Store points using a list
- Calculate the triangle perimeter
- Compare triangles based on their points
- Implement equality operator overloading

---

### Operations

| Method | Purpose |
|---|---|
| `add_point(point)` | Stores a point in the triangle |
| `perimeter()` | Computes the total length of the three sides |
| `is_equal(triangle)` | Compares the points of two triangles |
| `__eq__(triangle)` | Allows triangles to be compared using `==` |

---

### Operator Overloading

The `__eq__()` magic method allows the equality operator to be customized for `Triangle` objects.

Without operator overloading:

```python
t1.is_equal(t2)
```
## Project Structure
```
.
├── Countdown.py
├── Triangle_points.py
└── README.md
```
## Clone the Repository
```
git clone 
```
## Run Counter Project
```
python Countdown.py
```
## Run Triangle and Points Project
```
python Triangle_points.py
```
## Requirements
Make sure Python is installed on your system.
Check the installed Python version:
```
python --version
```