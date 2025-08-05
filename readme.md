# 🧠 NumPy Hands-On Examples

This repository contains multiple Python scripts that demonstrate hands-on examples using NumPy for numerical operations, array manipulations, and basic statistics.

---

## 📁 1. `1.hands_on.py`

### 📌 Description:
This script demonstrates basic NumPy array creation and operations, including:

- Creating a range array from 1 to 99
- Matrix transposition and multiplication
- Manual summation using a for loop

### 🧠 Operations:
- `np.arange(1,100)` — creates a 1D array from 1 to 99
- Matrix multiplication with its transpose
- Using `np.sum()` for array total
- Summing integers from 1 to 12 manually

---

## 📁 2. `2_Hands_on.py`

### 📌 Description:
This script shows how to generate random datasets and apply filtering and statistical calculations.

### 🔍 Code Comments Extracted:
- Generate a random dataset with integers from 1 to 50
- Filter values greater than 25 by replacing them with zero
- Calculate summary statistics: sum, average, standard deviation

### 🧠 Operations:
- `np.random.randint()` — create a 5x5 matrix with random integers
- Conditional filtering using NumPy indexing
- Summary statistics using `np.sum()`, `np.mean()`, `np.std()`

---

## 📁 3. `2_hands-on2.py`

### 📌 Description:
This script deals with 3D NumPy arrays and computes statistics along different axes.

### 🔍 Code Comments Extracted:
- Create a 3D random array
- Compute mean across axis 0
- Compute sum across axis 1
- Compute max across axis 2

### 🧠 Operations:
- `np.random.randint(0, 10, (3, 2, 4))` — create a 3D array (shape 3x2x4)
- Use of `np.mean()`, `np.sum()`, and `np.max()` with `axis` argument

---

## 📦 Requirements

- Python 3.x
- NumPy

```bash
pip install numpy
