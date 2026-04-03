import pandas as pd
#aggegrate functions are used to reduce a set of values to a single summary value that is 
# used to summarise the data often used with groupby( ) function

# work on whole dataframe
df=pd.read_csv("Pokemon1.csv")
# mean function can only apply to numeric values
a=df.mean(numeric_only=True)# numeric equals to true 
print(a)
b=df.sum(numeric_only=True)
print(b)
c=df.min(numeric_only=True)
print(c)
d=df.max(numeric_only=True)
print(d)

e=df.count()#counts the number of values in each coiumns
print(e)

# work on single column
# all above work on single column but specify column name 
g=df["Height"].mean(numeric_only=True)
print(g)
print(df["Height"].count())

group=df.groupby("Type1")# creates group objects similar ti map objects 
print(group)# so they need function
print(group["Height"].mean())
print(group["Weight"].sum())
print(group["Height"].max())
print(group["Height"].count())
