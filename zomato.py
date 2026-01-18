import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

dataframe = pd.read_csv("Zomato-data.csv")

def handleRate(value):
    value=str(value).split('/')
    value=value[0];
    return float(value)

dataframe['rate']=dataframe['rate'].apply(handleRate)

#dataframe.info() Get info about dataframe
#------Restaurant Type Count-------#
"""
print(dataframe.isnull().sum())
sns.countplot(x=dataframe['listed_in(type)'],palette="Set3")
plt.xlabel("Type of restaurant")
"""
#----------------------------------#
#------Types Of Restaurant preffered by people-------#
"""
grouped_data = dataframe.groupby('listed_in(type)')['votes'].sum()
result = pd.DataFrame({'votes': grouped_data})
plt.plot(result, c='green', marker='o')
plt.xlabel('Type of restaurant')
plt.ylabel('Votes')
"""
#----------------------------------#
#------Comparision of number of restaurants that accept online_orders-------#
"""
sns.countplot(x=dataframe['online_order'], palette="Set3")
"""
#----------------------------------#
"""
plt.hist(dataframe['rate'],bins=5)
plt.title('Ratings Distribution')
"""
#----------------------------------#
#--------------Approximate Cost for Couples--------------------#
"""
couple_data=dataframe['approx_cost(for two people)']
sns.countplot(x=couple_data,palette="Set3")
"""
#----------------Compare ratings between restaurants that
#  accept online orders and those that don't.------------------#
#----------------------------------#
"""
plt.figure(figsize = (6,6))
sns.boxplot(x = 'online_order', y = 'rate', data = dataframe, patch_artist=True,   # REQUIRED to fill color
    boxprops=dict(facecolor="skyblue"),
    medianprops=dict(color="red", linewidth=2),
    whiskerprops=dict(color="black"),
    capprops=dict(color="black"))"""
#---------------relationship between order mode (online_order) and restaurant type (listed_in(type))-------------------#

pivot_table = dataframe.pivot_table(index='listed_in(type)', columns='online_order', aggfunc='size', fill_value=0)
sns.heatmap(pivot_table, annot=True, cmap='YlGnBu', fmt='d')
plt.title('Heatmap')
plt.xlabel('Online Order')
plt.ylabel('Listed In (Type)')
#----------------------------------#
plt.show()