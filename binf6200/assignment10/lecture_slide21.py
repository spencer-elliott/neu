import numpy as np
import pandas as pd

df = pd.read_csv("data.csv",sep=',')
df.info()
print("Data from data.csv",df,sep='\n',end='\n\n')

# Extract TUMOUR type 1 observations
df1 = df[df.TUMOUR==1]
# Examine gene AA055368
print("TUMOUR 1, gene AA055368",df1['AA055368'],sep='\n',end='\n\n')
print("TUMOUR 1, gene AA055368, mean & stddev:",np.mean(df1['AA055368']), np.std(df1['AA055368']),sep='\n',end='\n\n')

# Write out TSV file, no index
df1.to_csv("data-1.txt",sep='\t',index=False)
