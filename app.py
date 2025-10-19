import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px 

# --- DATABASE CONNECTION SETTINGS ---
DB_USER = "root"
DB_PASS = "root"  
DB_HOST = "localhost"
DB_NAME = "securecheck"


connection_string = f"mysql+mysqlconnector://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"
engine = create_engine(connection_string)

@st.cache_data
def load_data():
    try:
        df = pd.read_sql("SELECT * FROM stops", con=engine)
        return df
    except Exception as e:
        st.error(f"Error loading data from database: {e}")
        return pd.DataFrame() 


df = load_data()


st.title("👮 SecureCheck: Police Post Digital Ledger")

if not df.empty:
    # --- Section 1: SQL-based Search Filters ---
    st.header("Search and Filter Traffic Stops")
    vehicle_search = st.text_input("Search by Vehicle Number")
    violation_filter = st.selectbox(
        "Filter by Violation",
        options=["All"] + list(df['violation'].unique())
    )

    
    filtered_df = df.copy()
    if vehicle_search:
        if 'vehicle_number' in filtered_df.columns:
            filtered_df = filtered_df[filtered_df['vehicle_number'].str.contains(vehicle_search, case=False, na=False)]
        else:
            st.warning("The 'vehicle_number' column does not exist in your table.")
            
    if violation_filter != "All":
        filtered_df = filtered_df[filtered_df['violation'] == violation_filter]

    # --- Section 2: Display Vehicle Logs ---
    st.subheader(f"Displaying {len(filtered_df)} Matching Records")
    st.dataframe(filtered_df)

    # --- Section 3: Data Analytics ---
    st.header("Dashboard Analytics")

    st.subheader("Top 10 Violation Types")
    violation_counts = df['violation'].value_counts().head(10)
    st.bar_chart(violation_counts)

    st.subheader("Stops by Driver Race")
    race_counts = df['driver_race'].value_counts()
    st.bar_chart(race_counts)

    
    st.subheader("Search Conducted Breakdown")
    search_counts = df['search_conducted'].value_counts().reset_index()
    search_counts.columns = ['Search Conducted', 'Count'] # Good names for the chart
    
    
    fig = px.pie(search_counts, 
                 values='Count', 
                 names='Search Conducted', 
                 title='Breakdown of Searches Conducted')
    
    
    st.plotly_chart(fig, use_container_width=True)
    

else:
    st.warning("No data was loaded from the 'stops' table. Please check your database.")