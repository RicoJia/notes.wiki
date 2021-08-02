import pandas as pd
FILE_NAME = "log.csv"
df = pd.read_csv(FILE_NAME, index_col = 0)
df.plot(x=df.index, y=df.columns)
