import numpy as np
import pandas as pd

arr = np.array([100, 200, 300, 400])
series2 = pd.Series(arr, index=['X', 'Y', 'Z', 'W'])
print( series2)
