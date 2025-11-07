import matplotlib.pyplot as plt 
from sklearn.preprocessing import MinMaxScaler 
from sklearn.preprocessing import StandardScaler 
import pandas as pd  
shopping=pd.read_excel("Shopping_data.xlsx")
print("Shopping Data") 
print(shopping) 
print("MinMax Scaler:") 
numeric_colum=shopping.select_dtypes(include='number').columns 
scaler=MinMaxScaler() 
shopping_normalized=pd.DataFrame(scaler.fit_transform(shopping[numeric_colum]),columns=numeric_colum) 
print(shopping_normalized.head()) 
print("Standard Scaler") 
numeric_colum1=shopping.select_dtypes(include="number").columns 
scaler=StandardScaler() 
shopping_standardized=pd.DataFrame(scaler.fit_transform(shopping[numeric_colum1]),columns=numeric_colum1) 
print(shopping_standardized.head()) 
plt.figure(figsize=(9,5)) 
plt.hist(shopping['Avg_Price'],bins=6,color='purple') 
plt.title("Sales Distribution" ) 
plt.xlabel("Average Price") 
plt.ylabel("Frequency") 
plt.show()