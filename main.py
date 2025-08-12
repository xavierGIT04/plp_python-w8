# COVID-19 Global Data Tracker

# 1. Data Loading & Exploration
# Goal: Load the dataset and explore its structure.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset from the CSV file
try:
    df = pd.read_csv('owid-covid-data.csv')
    print("Data loaded successfully.")
except FileNotFoundError:
    print("Error: 'owid-covid-data.csv' not found. Please download the file and place it in the same directory.")
    # You might want to exit or handle this more gracefully
    # sys.exit()

# Display the first few rows
print("\nFirst 5 rows of the dataset:")
print(df.head())


# Check for missing values in each column
print("\nMissing values per column:")
print(df.isnull().sum())

# Get a list of all columns
print("\nAll columns in the dataset:")
print(df.columns)

# 2. Data Cleaning
# Goal: Prepare data for analysis.

# Convert the 'date' column to datetime objects
df['date'] = pd.to_datetime(df['date'])

# Filter for specific countries of interest
countries_of_interest = ['United States', 'India', 'Brazil', 'United Kingdom', 'South Africa']
df_filtered = df[df['location'].isin(countries_of_interest)].copy()

# Fill missing numerical values with 0 for key columns, assuming they represent no cases/deaths/vaccinations
# Be cautious with this step; for some metrics, interpolation might be better
cols_to_fill = ['total_cases', 'total_deaths', 'total_vaccinations']
for col in cols_to_fill:
    df_filtered[col] = df_filtered[col].fillna(0)

# Check for null values in the filtered data again
print("\nMissing values in filtered data:")
print(df_filtered.isnull().sum())

# 3. Exploratory Data Analysis (EDA)
# Goal: Generate descriptive statistics & explore trends.

# Set the style for the plots
sns.set_style("whitegrid")
plt.figure(figsize=(15, 8))

# Plot total cases over time for selected countries
plt.figure(figsize=(15, 8))
for country in countries_of_interest:
    country_data = df_filtered[df_filtered['location'] == country]
    plt.plot(country_data['date'], country_data['total_cases'], label=country)

plt.title('Total COVID-19 Cases Over Time')
plt.xlabel('Date')
plt.ylabel('Total Cases')
plt.legend()
plt.tight_layout()
plt.show()

# Plot total deaths over time for selected countries
plt.figure(figsize=(15, 8))
for country in countries_of_interest:
    country_data = df_filtered[df_filtered['location'] == country]
    plt.plot(country_data['date'], country_data['total_deaths'], label=country)

plt.title('Total COVID-19 Deaths Over Time')
plt.xlabel('Date')
plt.ylabel('Total Deaths')
plt.legend()
plt.tight_layout()
plt.show()

# Calculate the death rate for the latest date available for each country
latest_data = df_filtered.loc[df_filtered.groupby('location')['date'].idxmax()]
latest_data['death_rate'] = (latest_data['total_deaths'] / latest_data['total_cases']) * 100

print("\nLatest Death Rate (%):")
print(latest_data[['location', 'death_rate']].sort_values(by='death_rate', ascending=False))

# 4. Visualizing Vaccination Progress
# Goal: Analyze vaccination rollouts.

plt.figure(figsize=(15, 8))
for country in countries_of_interest:
    country_data = df_filtered[df_filtered['location'] == country]
    # Filter out 0s to avoid a misleading flat line at the beginning
    vacc_data = country_data[country_data['total_vaccinations'] > 0]
    plt.plot(vacc_data['date'], vacc_data['total_vaccinations'], label=country)

plt.title('Total Vaccinations Over Time')
plt.xlabel('Date')
plt.ylabel('Total Vaccinations')
plt.legend()
plt.tight_layout()
plt.show()

# Optional: Plotly Choropleth Map (requires installation)
# import plotly.express as px
#
# # Get the latest data for each country
# latest_data = df.loc[df.groupby('location')['date'].idxmax()].dropna(subset=['iso_code', 'total_cases'])
#
# fig = px.choropleth(latest_data, locations="iso_code",
#                     color="total_cases", # color based on total cases
#                     hover_name="location", # show country name on hover
#                     color_continuous_scale=px.colors.sequential.Plasma,
#                     title='Global Total COVID-19 Cases')
# fig.show()