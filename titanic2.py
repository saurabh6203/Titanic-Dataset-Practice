import numpy as np;
import pandas as pd;
import matplotlib.pyplot as plt;
import seaborn as sns;

dataset=pd.read_csv("titanic.csv")

mn=np.mean(dataset["Age"])
sns.histplot(x="Age", data=dataset,bins=[i for i in range(0,81,10)])
plt.plot([mn for i in range(0,300)],[i for i in range(0,300)],c="red")

plt.show()