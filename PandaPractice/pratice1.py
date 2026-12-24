# test_pandas.py — place this in your project folder
import pandas as pd


# SERIES = a pandas 1-D labeled array that can hold any data type, Think of it like a single column in a spreadsheet 
data = [100.78,200,300,'hey',False]

series = pd.Series(data, index=['a','b','c','d','e'])
print(series)
print(series.loc["b"])

series.loc["b"]=69     # now the value at index b will be 69 instead of 200
print(series.loc["b"])

# to access from index position: iloc[]
print(series.iloc[4])

# Filter by value
data2 = [100,102,104,200,202]
series2 = pd.Series(data2, index=['#1','#2','#3','#4','#5'])

print(series2[series2<200]) # print values under 200

calories = {
    "Day 1": 1750,
    "Day 2": 2100,
    "Day 3": 1700
}
series3 = pd.Series(calories)
print(series3.loc["Day 3"])
series3.loc["Day 3"] += 500
print(series3.loc["Day 3"])

print(series3[series3 < 2000])


# DATAFRAME = a tabular data structure with rows and columns (2-D), similar to excel spreadsheet
empData = {
    "Name": ["Spongebob", "Patrick", "Squidward"],
    "Age":[30,35,50]
}

dataFrame = pd.DataFrame(empData,index=["Employee 1","Employee 2", "Employee 3"])


print(dataFrame)
print(dataFrame.loc["Employee 1"])
print(dataFrame.iloc[0])


# adding new column
dataFrame["Job"] = ["Cook","N/A","Cashier"]

# adding a new row
#made new row:
new_row = pd.DataFrame([{"Name": "Sandy", "Age":28, "Job":"Engineer"}], index=["Employee 4"])
# adding the new row in the dataFrame:
dataFrame = pd.concat([dataFrame, new_row])

print(dataFrame)


# adding new rows
new_rows = pd.DataFrame([{"Name": "Mandy", "Age":30, "Job":"Research"},
                         {"Name": "Gandy", "Age":36, "Job":"Manager"},
                         {"Name": "Handy", "Age":26, "Job":"Designer"}
                         ], index=["Employee 4","Employee 5","Employee 6"])

dataFrame = pd.concat([dataFrame, new_rows])

print(dataFrame)

