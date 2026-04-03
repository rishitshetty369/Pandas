import pandas as pd

df=pd.read_csv("Pokemon1.csv")

# filtering keeping rows that meet condition
tall_pokemon=df[df["Height"]>=2]# call dataframe pass condition with column name
print(tall_pokemon)
heavy_pokemon=df[df["Weight"]>100]
print(heavy_pokemon)
legwndary=df[df["Legendary"]==True]# since 1 can be equal to boolean true
print(legwndary)

water_type=df[(df["Type1"]=="Water") | (df["Type2"]=="Water")]# using c or to give two conditions
print(water_type)

fire=df[(df["Type1"]=="Fire")  & (df["Type2"]=="Flying")]
print(fire)