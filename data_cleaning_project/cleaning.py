import pandas as pd


df = pd.read_csv('laptopData.csv')
print("Rows before:", len(df))


df = df.drop_duplicates()
print("Rows after duplicates removed:", len(df))
print("Duplicates remaining:", df.duplicated().sum())


df['Price'] = df['Price'].fillna(df['Price'].mean())


df['Company'] = df['Company'].fillna(df['Company'].mode()[0])
df['TypeName'] = df['TypeName'].fillna(df['TypeName'].mode()[0])
df['OpSys'] = df['OpSys'].fillna(df['OpSys'].mode()[0])
df['Cpu'] = df['Cpu'].fillna(df['Cpu'].mode()[0])
df['Gpu'] = df['Gpu'].fillna(df['Gpu'].mode()[0])
df['Memory'] = df['Memory'].fillna(df['Memory'].mode()[0])
df['ScreenResolution'] = df['ScreenResolution'].fillna(df['ScreenResolution'].mode()[0])
df['Ram'] = df['Ram'].fillna(df['Ram'].mode()[0])
df['Weight'] = df['Weight'].fillna(df['Weight'].mode()[0])
df['Inches'] = df['Inches'].fillna(df['Inches'].mode()[0])


print("\nMissing values after filling:")
print(df.isnull().sum())


df = df[df['Weight'] != '?']
df['Weight'] = df['Weight'].str.replace('kg', '').astype(float)
print("\nWeight fixed!")


df = df[df['Ram'] != '?']
df['Ram'] = df['Ram'].str.replace('GB', '').astype(int)
print("Ram fixed!")


df = df.rename(columns={
    'Weight': 'Weight_kg',
    'Ram': 'Ram_GB'
})


df.to_csv('laptopData_cleaned1.csv', index=False)
print("\nDataset saved successfully!")
print("Final shape:", df.shape)