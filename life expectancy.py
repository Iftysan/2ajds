import pandas as pd 
mport numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns 

data = pd.read_csv('gapminder(2007).csv')
data.head()
data.info()
data.isnull().any()

labels =['population','life_exp', 'gdp_cap']

for 1 in labels:
    sns.boxplot(y=data[1], palette='winter')
    plt.show()

sns.boxplot(y='gdp_cap', x='continent', data=data, palette='virdis')
sns.boxplot(y='life_exp', x='continent', data=data, palette='virdis')

sns.violinplot(y='gdp_cap', x='continent', data=data, palette='bright')
sns.violinplot(y='life_exp', x='continent', data=data, palette='bright')

for 1 in labels:
    sns.kdeplot(data[1])
    plt.show()

for 1 in labels:
    plt.hist(data[1])
    plt.xlabel(1)
    plt.show()

for 1 in labels:
    sns.distplot(data[1])
    plt.show()
    print("Skewness is :", data[1].skew())