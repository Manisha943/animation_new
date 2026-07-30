import pandas as pd

data = {'a': 10, 'b': 20, 'c': 30, 'd': 40}
s = pd.Series(data, index=['d', 'b', 'a', 'c'])
print(s)
