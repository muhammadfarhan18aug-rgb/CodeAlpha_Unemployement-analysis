import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df1 = pd.read_csv('Unemployment in India.csv')
df2 = pd.read_csv('Unemployment_Rate_upto_11_2020.csv')

df1.columns = df1.columns.str.strip()
df2.columns = df2.columns.str.strip()

df1.dropna(inplace=True)
df2.dropna(inplace=True)

df1['Date'] = pd.to_datetime(df1['Date'].str.strip(), format='%d-%m-%Y')
df2['Date'] = pd.to_datetime(df2['Date'].str.strip(), format='%d-%m-%Y')

plt.figure(figsize=(10, 5))
national_trend = df1.groupby('Date')['Estimated Unemployment Rate (%)'].mean()
plt.plot(national_trend.index, national_trend.values, marker='o', linestyle='-', color='b')
plt.title('Average Unemployment Rate in India (May 2019 - June 2020)')
plt.xlabel('Date')
plt.ylabel('Unemployment Rate (%)')
plt.grid(True)
plt.axvline(pd.to_datetime('2020-03-24'), color='r', linestyle='--', label='COVID-19 Lockdown')
plt.legend()
plt.tight_layout()
plt.savefig('unemployment_trend.png')
plt.close()

df2['Period'] = np.where(df2['Date'] < '2020-04-01', 'Pre-Covid', 'Covid')
state_impact = df2.groupby(['Region', 'Period'])['Estimated Unemployment Rate (%)'].mean().unstack()
state_impact.sort_values(by='Covid', ascending=False, inplace=True)

plt.figure(figsize=(14, 7))
state_impact.plot(kind='bar', figsize=(14, 7), color=['red', 'blue'])
plt.title('Unemployment Rate by State: Pre-COVID vs COVID Period (2020)')
plt.ylabel('Average Unemployment Rate (%)')
plt.xlabel('State')
plt.legend(title='Period')
plt.tight_layout()
plt.savefig('state_covid_impact.png')
plt.close()

peak_unemployment = df1[df1['Date'] == '2020-04-30']['Estimated Unemployment Rate (%)'].mean()
pre_covid_avg = df1[df1['Date'] < '2020-03-01']['Estimated Unemployment Rate (%)'].mean()

print("\n--- TASK 2 RESULTS: UNEMPLOYMENT ANALYSIS ---")
print(f"Peak Unemployment in April 2020: {peak_unemployment:.2f}%")
print(f"Pre-Covid Avg (2019-Feb 2020): {pre_covid_avg:.2f}%")
print("Visualizations successfully saved as 'unemployment_trend.png' and 'state_covid_impact.png'.")