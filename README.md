# SecureCheck: Police Log Project

This is a Streamlit dashboard that connects to a local MySQL database to analyze police traffic stop data.

## How to Run This Project

**This project is designed to be run locally.**

1.  **Install Libraries:**
    * Install all required libraries:
    * `pip install -r requirements.txt`

2.  **Create MySQL Database:**
    * In MySQL, create a new database (schema) named `securecheck`.

3.  **Load the Data:**
    * Open `process_data.py` and change the `DB_PASS` variable to your MySQL root password.
    * Run the script from your terminal:
    * `python process_data.py`
    * This will create the `stops` table and load it with data from `cleaned_traffic_stops.csv`.

4.  **Run the Streamlit App:**
    * Open `app.py` and change the `DB_PASS` variable to your MySQL root password.
    * Run the app from your terminal:
    * `streamlit run app.py`