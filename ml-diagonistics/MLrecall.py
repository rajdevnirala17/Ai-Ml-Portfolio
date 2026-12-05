import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("titanic.csv")
print(data.head())
print(data.shape)
data.info()
print(data.describe()) 
