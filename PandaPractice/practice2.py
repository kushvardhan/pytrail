import pandas as pd

df = pd.read_csv("pokemon.csv")

# print(df)

# to print all the data:
print(df.to_string())

df2 = pd.read_json("pokemon.json")

print(df2.to_string())