import pandas as pd
# data cleaning is process of removing /fixing incomplete ,unwabted and irrevalant datas
# 75% work donr i pandas is data cleaning
df=pd.read_csv("Pokemon1.csv")
# drop irrevalent columns
a=df.drop(columns=["Legendary","No"])# write drop columns=list of column
print(a)

# handelling missinh\g data
# dropna means drop not available
b=df.dropna(subset=["Height","Type2"])# remove row with missing value in specified column through subset

c=df.fillna({"Type2":"None"})# fill not available values pass dictionary
print(c)

# fix incosistent values. using replace pass dictionary
df["Type1"]=df["Type1"].replace({"Grass":"GRASS","Fire":"FIRE"})
print(df)

# standardize text
df["Name"]=df["Name"].str.lower()# lower all name column text
print(df)

# fix data types
df["Legendary"]=df["Legendary"].astype(bool)# use as type to change data type
print(df)

# removing duplicates
df=df.drop_duplicates()
print(df)