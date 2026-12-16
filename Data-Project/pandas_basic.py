#Reading
import pandas as pd

data={
    'Name' : ['Krishna' , 'Shravani' , 'Vaishnavi', 'Khushal', 'Zankhna', 'Himaksh'],
    'Age' : [20,15,17,22,20,5],
    'City' : ['Ahmedabad' , 'Nashik' , 'Jalgaon' , 'Dhule', 'Ahmedabad', 'Jamnagar']
}
df=pd.DataFrame(data)

#Accesing
df.to_csv('data.csv' , index=False)
df=pd.read_csv('data.csv')
ages=df['Name']
print(ages)

#Filtering
Filtered_df=df[df['Age']>18]
print(Filtered_df)

#Sorting
sorted_df=df.sort_values(by='Age')
print(sorted_df)

#adding new column
df['Salary']=[20000,8000,12000,26000,25000,5000]
print(df)

#Modify
df.at[5, 'Age' ]=25
print(df)
