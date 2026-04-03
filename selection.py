import pandas as pd

df=pd.read_csv("Pokemon1.csv")

# select by column 
print(df["Name"])
print(df["Name"].to_string())
print(df["Height"])
# to select multiple columns pass a list of column names
print(df[["Name","Height","Weight"]])

# selection by label 
print(df.loc[0])

a=pd.read_csv("Pokemon1.csv",index_col="Name")# to refer by name column insted of indexing numbers
print(a)
print(a.loc["Pikachu"])
# to print only selected columns give comma and list of columns needed
print(a.loc["Charizard",["Height","Weight"]])# pass list to specify the colums needed for selected row not display entire colum

# take a section selected between rows 
print(a.loc["Charizard":"Blastoise"])# selects rows between charizard and blastroise and displays them all
# iloc for selecting by index 
print(a.iloc[0:11:2,0:3])# step and range for row , range column

pokemon=input("enter pokemon name :")
try:
    print(a.loc[pokemon])
except KeyError:
    print(f"{pokemon} not found")