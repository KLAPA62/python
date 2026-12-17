import pandas as pd

file_path = r"C:\Users\T360-v3-OPDA-s06\Downloads\files\employees-with-header.xlsx"

df = pd.read_excel(file_path, engine="openpyxl")

print("\nElső 5 rekord:")
print(df.head())

print("\nRekordok száma:")
print(len(df))

print("\nOszlopok:")
print(df.columns.tolist())

print("\nAdattípusok:")
print(df.dtypes)

print("\nNULL értékek száma:")
print(df.isnull().sum())

print("\nOszloponkénti minimum:")
print(df.min(numeric_only=True))

print("\nOszloponkénti maximum:")
print(df.max(numeric_only=True))
