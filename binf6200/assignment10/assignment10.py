# BINF6200
# Assignment 10
# By Spencer Elliott

# Takes a proteomics TSV file and determines the number of genes with 2+ distinct peptides in all samples, and in at least one sample.
# Usage example: python3 assignment10.py proteomics.summary.tsv

import numpy as np
import pandas as pd
import sys

filename = sys.argv[1]
df = pd.read_csv(filename,sep='\t')

print("Number of genes with at least two distinct peptides...")

# Genes with 2+ peptides in all samples
min2 = (df.min()>=2)
print("In all samples:", sum(min2))

# Genes with 2+ peptides in at least one sample
max2 = (df.max()>=2)
print("In at least one sample:", sum(max2))
