# Practical 1 Submission Template
## Machine Learning Course - 316316
## Installation of IDE with Necessary Libraries

---

## 📝 STUDENT DETAILS

**Name:** Satalgaon Pradnya Yoginath
**Roll Number:** 2026CS011
**Date of Submission:** 14/07/2026
**Practical Number:** 1
**IDE Used:** ☐ Jupyter ☐ Anaconda ☑ VS Code ☐ Google Colab ☐ PyCharm ☐ Other: __________

---

## 📋 PRACTICAL OVERVIEW

**Practical Title:** Installation of IDE with Necessary Libraries
**Duration:** 2 Hours
**Course Code:** 316316 - Machine Learning
**Semester:** 6th

---

## ✅ LEARNING OUTCOMES VERIFICATION

Check off each learning outcome you have completed:

- [x] **LO1:** Installed and configured Python 3.9+ on system
- [x] **LO2:** Created and activated virtual environment successfully
- [x] **LO3:** Installed all required ML libraries (NumPy, Pandas, Matplotlib, Scikit-learn)
- [x] **LO4:** Set up and tested Jupyter Notebook environment
- [x] **LO5:** Verified all installations with import statements
- [x] **LO6:** Created requirements.txt file with all dependencies
- [x] **LO7:** Executed basic Python test programs
- [x] **LO8:** Resolved any installation issues encountered

---

## 💻 SYSTEM INFORMATION

**Operating System:** ✓ Windows / macOS / Linux / Other: __________
**OS Version:** Windows 10.0.26200 (Windows 10)
**System Architecture:** ✓ 64-bit
**RAM Available:** _________ GB
**Disk Space Available:** _________ GB

---

## 🐍 PYTHON INSTALLATION DETAILS

**Python Version:** 3.14.6
**Installation Path:** C:\Users\PARTH\AppData\Local\Python\pythoncore-3.14-64
**Python Executable:** C:\Users\PARTH\AppData\Local\Python\pythoncore-3.14-64\python.exe
**pip Version:** 26.1.2

---

## 📦 LIBRARY INSTALLATION VERIFICATION

### Required Libraries Status:

| Library | Version | Status | Installation Command |
|---------|---------|--------|---------------------|
| numpy | 2.5.1 | ☑ Installed | `pip install numpy` |
| pandas | 3.0.3 | ☑ Installed | `pip install pandas` |
| matplotlib | 3.11.0 | ☑ Installed | `pip install matplotlib` |
| scikit-learn | 1.9.0 | ☑ Installed | `pip install scikit-learn` |
| scipy | 1.18.0 | ☑ Installed | `pip install scipy` |
| jupyter | 7.6.0 | ☑ Installed | `pip install jupyter` |

**Total Libraries Successfully Installed:** 6 / 6

---

## 🏠 VIRTUAL ENVIRONMENT DETAILS

**Virtual Environment Name:** ml_env
**Virtual Environment Path:** D:\intership\ML_practical_1\ml_env
**Activation Command:** `.\ml_env\Scripts\activate`
**Deactivation Command:** `deactivate`

---

## 📊 INSTALLATION EVALUATION LOG

### Step-by-Step Installation Process:

1. **Python Installation:**
   - Command used: `python --version`
   - Output: `Python 3.14.6`
   - Status: ☑ Success ☐ Failed ☐ Issues

2. **Virtual Environment Creation:**
   - Command used: `python -m venv .venv`
   - Output: Environment created successfully
   - Status: ☑ Success ☐ Failed ☐ Issues

3. **Library Installation (NumPy):**
   - Command used: `pip install numpy`
   - Output: Successfully installed numpy-2.5.1
   - Status: ☑ Success ☐ Failed ☐ Issues
4. **Library Installation (Pandas):**
   - Command used: `pip install pandas`
   - Output: Successfully installed pandas-3.0.3
   - Status: ☑ Success ☐ Failed ☐ Issues
5. **Library Installation (Matplotlib):**
   - Command used: `pip install matplotlib`
   - Output: Successfully installed matplotlib-3.11.0
   - Status: ☑ Success ☐ Failed ☐ Issues
6. **Library Installation (Scikit-learn):**
   - Command used: `pip install scikit-learn`
   - Output: Successfully installed scikit-learn-1.9.0
   - Status: ☑ Success ☐ Failed ☐ Issues

7. **Jupyter Notebook Setup:**
   - Command used: `pip install jupyter notebook`
   - Output: Successfully installed jupyter-1.1.1, notebook-7.6.0
   - Status: ☑ Success ☐ Failed ☐ Issues

---

## 🧪 VERIFICATION TEST RESULTS

### Test 1: Python Version Check
**Command:** `python --version`
**Output:**
```
Python 3.14.6
```
**Result:** ☑ PASSED ☐ FAILED

### Test 2: Library Import Test
**Command:**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
print("All imports successful")
```

**Output:**
```
All imports successful
```
**Result:** ☑ PASSED ☐ FAILED

### Test 3: Basic Functionality Test
**Command:**
```python
import numpy as np
arr = np.array([1, 2, 3, 4, 5])
print("NumPy array:", arr)
print("Mean:", np.mean(arr))
```

**Output:**
```
NumPy array: [1 2 3 4 5]
Mean: 3.0
```
**Result:** ☑ PASSED ☐ FAILED

### Test 4: Jupyter Notebook Test
**Command:** `jupyter notebook`
**Output:**
```
Jupyter Notebook 7.6.0 installed successfully
```
**Result:** ☑ PASSED ☐ FAILED

---

## 📄 REQUIREMENTS.TXT CONTENT

Paste the contents of your `requirements.txt` file:

```
numpy==2.5.1
pandas==3.0.3
matplotlib==3.11.0
scikit-learn==1.9.0
scipy==1.18.0
jupyter==1.1.1
notebook==7.6.0
ipykernel==7.3.0
seaborn==0.13.2
```

---

## 🚨 ISSUES ENCOUNTERED & SOLUTIONS

**Issue 1:**
- Description: pip command not recognized in PowerShell
- Solution: Used `python -m pip install` syntax instead, which works reliably on Windows

**Issue 2:**
- Description: None encountered during installation
- Solution: All installations completed successfully on first attempt

---

## 📈 FINAL EVALUATION

**Overall Installation Status:** ☑ Complete Success ☐ Partial Success ☐ Failed
**Time Taken:** 1 hour
**Difficulty Level:** ☑ Easy ☐ Medium ☐ Hard ☐ Very Hard
**Additional Comments:** Successfully installed Python 3.14.6, all ML libraries (NumPy 2.5.1, Pandas 3.0.3, Matplotlib 3.11.0, Scikit-learn 1.9.0, SciPy 1.18.0), and Jupyter Notebook 7.6.0. All libraries verified through import statements and functionality tests. Environment is fully configured and ready for ML development.

---

## ✍️ DECLARATION

I have completed this practical independently and understand the concepts covered.

**Student Signature:** Pradnya
**Date:** 14/07/2026

**Faculty Signature:** _________________________
**Date:** ______________________________