import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns 

data = pd.read_csv('gapminder(2007).csv')
data.head()
data.info()
data.isnull().any()

labels =['population','life_exp', 'gdp_cap']

for i in labels:
    sns.boxplot(y=data[i], palette='winter')
    plt.show()

sns.boxplot(y='gdp_cap', x='continent', data=data, palette='virdis')
sns.boxplot(y='life_exp', x='continent', data=data, palette='virdis')

sns.violinplot(y='gdp_cap', x='continent', data=data, palette='bright')
sns.violinplot(y='life_exp', x='continent', data=data, palette='bright')

for i in labels:
    sns.kdeplot(data[i])
    plt.show()

for i in labels:
    plt.hist(data[i])
    plt.xlabel(i)
    plt.show()

for i in labels:
    sns.distplot(data[i])
    plt.show()
    print("Skewness is :", data[i].skew())