import pandas as pd
df = pd.read_csv('Users/kaneroche/Documents/Risk Analysis Project/breach_report.csv')
print(df.shape)
print(df.head())
print(df.columns)
df = df.rename(columns={'javax.faces.component.UIPanel@73c68dd4':'Covered Entity Name','javax.faces.component.UIPanel@54b49add':'Portal Flag'})
df['Breach Submission Date'] = pd.to_datetime(df['Breach Submission Date'])
print(df['Type of Breach'].value_counts())
print(df.head(2))
print(df['Covered Entity Type'].value_counts())
print(df['Individuals Affected'].sum())
df['Month']=df['Breach Submission Date'].dt.to_period('M')
print(df['Month'].value_counts().sort_index())
print(df['Breach Submission Date'].min(),df['Breach Submission Date'].max())
print(df.groupby('Covered Entity Type')['Individuals Affected'].sum().sort_values(ascending=False))

writer = pd.ExcelWriter('Users/kaneroche/Documents/Risk Analysis Project/breach_summary.xlsx')
df['Month'].value_counts().to_excel(writer, sheet_name='Trend by Month')
df['Type of Breach'].value_counts().to_excel(writer, sheet_name='Breach Types')
df.groupby('Covered Entity Type')['Individuals Affected'].sum().sort_values(ascending=False).to_excel(writer, sheet_name='Records by Entity')
writer.close()


