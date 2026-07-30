import numpy as np
import pandas as pd

arr = np.array([[10, 20, 30], [40, 50, 60]])
df2 = pd.DataFrame(arr, index=['Row1', 'Row2'], columns=['Col1', 'Col2', 'Col3'])
print(df2)
