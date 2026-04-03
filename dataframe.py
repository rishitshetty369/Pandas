import pandas as pd
# takes dictionary
data={"name":['spongebob','patrick','squidward'],
      "age":[12,34,56]}

s=pd.DataFrame(data,index=['employee1','employee2','employee3'])
print(s)
print(s.loc['employee2'])# select by row

print(s.iloc[1])# row by index

# adding a new column 
s['job']=['owner','cashier','salesman']
print(s)
# add new row (create new DataFrame and concatinate with old)
new_row=pd.DataFrame([{'name':'cathy','job':'engineer','age':25},{'name':'auther','age':'35','job':'owner'}],index=['employee3','employee4'])
# use concat or append
df=pd.concat([s,new_row])
print(df)