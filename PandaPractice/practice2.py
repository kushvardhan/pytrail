import pandas as pd

df = pd.read_csv("pokemon.csv", index_col="Name")

# print(df)

# to print all the data:
#print(df.to_string())

df2 = pd.read_json("pokemon.json")

# print(df2.to_string())

# selection by column
# print(df["Name"].to_string())
# print(df[["Name", "Height","Weight"]].to_string())

# selection by rows
# print(df.loc[0])    # 1st row

# by doing this : pd.read_csv("pokemon.csv", index_col="Name") now we can search the row by its name
#print(df.loc["Pikachu"])

# to show the rows with selected rows, just pass the python list in the 2nd parameter.
#print(df.loc["Charizard",["Height","Weight"]])

# to select the range of rows using ":" slice operator
#print(df.loc["Charizard":"Blastoise",["Height","Weight"]])

# to select first 10 rows
#print(df.iloc[0:11])

# to select every 2nd row till 11
#print(df.iloc[0:11:2])

# to select every 2nd row till 11 with first 3 columns only
#print(df.iloc[0:11:2, 0:3])



# Exercise: Let user input the pokemon name and then show their property

# pokemon = input("Enter a Pokemon Name: ")

# try:
#     print(df.loc[pokemon])
# except KeyError:
#     print(f"{pokemon} not found")


# Filtering = Keeping the rows that match a condition

tall_pokemon= df[df["Height"]>=2]
heavy_pokemon= df[df["Weight"]>=50]
legendary_pokemon= df[df["Legendary"]==1]
flying_water_pokemon= df[(df["Type1"]=="Water") & (df["Type2"]=="Flying")]

water_water_pokemon= df[(df["Type1"]=="Water") | (df["Type2"]=="Water")]



print(flying_water_pokemon)
print(water_water_pokemon)