import pandas as pd
from sqlalchemy import create_engine
import sys

# --- DATABASE CONNECTION SETTINGS ---
DB_USER = "root"
DB_PASS = "root"  
DB_HOST = "localhost"
DB_NAME = "securecheck"         


file_name = "cleaned_traffic_stops.csv"

try:
    connection_string = f"mysql+mysqlconnector://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"
    engine = create_engine(connection_string)
    with engine.connect() as conn:
        print("Database connection successful.")
except Exception as e:
    print(f"Error creating database engine: {e}")
    sys.exit(1)

# Step 1: Load the cleaned dataset
try:
    print(f"Loading data from {file_name}...")
    df = pd.read_csv(file_name)
    print(f"Loaded {len(df)} rows from the CSV file.")
    
    
    df['search_type'] = df['search_type'].fillna(value=None)
    
except FileNotFoundError:
    print(f"Error: The file '{file_name}' was not found.")
    sys.exit(1)
except Exception as e:
    print(f"Error reading CSV: {e}")
    sys.exit(1)

# Step 2: Insert data into MySQL
try:
    print("Inserting data into MySQL... This may take a moment.")
    
    df.to_sql('traffic_stops', con=engine, if_exists='append', index=False)
    
    print(f"Successfully inserted {len(df)} rows into the 'traffic_stops' table!")

except Exception as e:
    print(f"--- ERROR INSERTING DATA ---")
    print(f"Error: {e}")