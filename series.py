import pandas as pd
# series is a 1 dimentional array (like only 1 column)

data=[100,102,104]
# Series function S capital  makes data as series
series=pd.Series(data)
print(series)
datas=[19.00,50.67,890.76]
s=pd.Series(datas)
print(s)# see the type changing

a=[100,102,104]
d=pd.Series(a,index=['apartment 1','apartment 2','apartment 3'])
print(d)
# loc property location by label
print(d.loc['apartment 1'])  # loc location by label
d.loc['apartment 3']=108
print(d.loc['apartment 3'])
# iloc for index 0,1,2,3 etc
print(d.iloc[1])

data1=[100,200,105,245,300]
x=pd.Series(data1,['a','b','c','d','e'])# works even when we do not erite index keyword
print(x[x>200])

# can also pass dictionary for series and key becomes label(index)
calories={'day1':100,'day2':200,'day3':300}
c=pd.Series(calories)
c.loc['day3']+=400# increase  previous value by 400

# print selected on condition 
print(c[c>200])