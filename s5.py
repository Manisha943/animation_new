import pandas as pd

s1 = pd.Series([10, 20, 30], index=['x', 'y', 'z'])
s2 = pd.Series([40, 50, 60], index=['x ', 'y', 'z'])

data = {'A': s1, 'B': s2}
df3 = pd.DataFrame(data)
print( df3)
