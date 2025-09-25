def check_libraries():
    libraries = {
        "numpy": "import numpy as np; print(np.arange(5))",
        "pandas": "import pandas as pd; print(pd.DataFrame({'a':[1,2],'b':[3,4]}))",
        "matplotlib": "import matplotlib.pyplot as plt; plt.plot([1,2,3],[4,5,6]); plt.close(); print('matplotlib ok')",
        "requests": "import requests; r = requests.get('https://httpbin.org/get'); print('requests ok:', r.status_code)",
        "scipy": "import scipy; print('scipy ok, version:', scipy.__version__)"
    }

    for lib, code in libraries.items():
        try:
            exec(code)
        except Exception as e:
            print(f"[FAIL] {lib}: {e}")
        else:
            print(f"[OK] {lib}")

if __name__ == "__main__":
    check_libraries()