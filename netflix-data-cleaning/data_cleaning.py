import pandas as pd

# Load dataset
df = pd.read_csv('netflix_dataset_sample.csv')

# Remove duplicates
df.drop_duplicates(inplace=True)

# Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# Convert date_added to datetime
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# Convert release_year to numeric
df['release_year'] = pd.to_numeric(df['release_year'], errors='coerce')

# Strip whitespace from text fields
for col in ['title', 'type', 'director', 'cast', 'country', 'rating', 'duration', 'listed_in']:
    df[col] = df[col].astype(str).str.strip()

# Save cleaned dataset
df.to_csv('netflix_dataset_cleaned.csv', index=False)

print("Data cleaning complete. Cleaned file saved as 'netflix_dataset_cleaned.csv'")
