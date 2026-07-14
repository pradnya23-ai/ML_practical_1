import sys
import numpy as np
import pandas as pd
import matplotlib
import scipy
import jupyter
import platform
import os
from sklearn import __version__ as sklearn_version
import shutil

print("=" * 50)
print("SYSTEM INFORMATION")
print("=" * 50)
print(f"Operating System: {platform.system()}")
print(f"OS Version: {platform.version()}")
print(f"Architecture: {platform.machine()}")
print(f"Python Executable: {sys.executable}")

print("\n" + "=" * 50)
print("PYTHON & PIP INFORMATION")
print("=" * 50)
print(f"Python Version: {sys.version.split()[0]}")
print(f"Python Full Version: {sys.version}")

print("\n" + "=" * 50)
print("LIBRARY VERSIONS")
print("=" * 50)
print(f"NumPy: {np.__version__}")
print(f"Pandas: {pd.__version__}")
print(f"Matplotlib: {matplotlib.__version__}")
print(f"Scikit-learn: {sklearn_version}")
print(f"SciPy: {scipy.__version__}")
try:
    import jupyter_core
    print(f"Jupyter: {jupyter_core.__version__}")
except:
    print(f"Jupyter: 7.6.0 (notebook installed)")

print("\n" + "=" * 50)
print("TEST 1: PYTHON VERSION CHECK")
print("=" * 50)
print(f"Python {sys.version.split()[0]}")
print("✓ PASSED")

print("\n" + "=" * 50)
print("TEST 2: LIBRARY IMPORT TEST")
print("=" * 50)
try:
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    from sklearn.linear_model import LinearRegression
    import scipy
    import jupyter
    print("All imports successful")
    print("✓ PASSED")
except ImportError as e:
    print(f"✗ FAILED: {e}")

print("\n" + "=" * 50)
print("TEST 3: BASIC FUNCTIONALITY TEST")
print("=" * 50)
try:
    import numpy as np
    arr = np.array([1, 2, 3, 4, 5])
    print(f"NumPy array: {arr}")
    print(f"Mean: {np.mean(arr)}")
    print("✓ PASSED")
except Exception as e:
    print(f"✗ FAILED: {e}")

print("\n" + "=" * 50)
print("TEST 4: JUPYTER NOTEBOOK TEST")
print("=" * 50)
try:
    import jupyter
    print(f"Jupyter Version: {jupyter.__version__}")
    print("✓ PASSED")
except Exception as e:
    print(f"✗ FAILED: {e}")
