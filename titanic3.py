import numpy as np;
import pandas as pd;
import matplotlib.pyplot as plt;
import seaborn as sns;

dataset=pd.read_csv("titanic.csv")

print(dataset["Age"].mean)
print(dataset["Pclass"].max)