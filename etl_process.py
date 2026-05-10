import sqlite3

# --- 1. EXTRACT ---
# Simulating raw data from a source (like an API or CSV)
raw_data = [
    {"name": "hanehje", "age": 25, "city": "cebu"},
    {"name": "alex", "age": 17, "city": "manila"},
    {"name": "jorj", "age": 30, "city": "davao"}
]

def run_etl():
    print("Starting ETL Process...")

    # --- 2. TRANSFORM ---
    # We only want adults (age >= 18) and we want names capitalized
    transformed_data = []
    for person in raw_data:
        if person["age"] >= 18:
            clean_person = (
                person["name"].upper(), 
                person["age"], 
                person["city"].title()
            )
            transformed_data.append(clean_person)
    
    print(f"Transformed {len(transformed_data)} records.")

    # --- 3. LOAD ---
    # Connect to SQLite (creates database.db if it doesn't exist)
    conn = sqlite3.connect("my_data.db")
    cursor = conn.cursor()

    # Create a table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            name TEXT,
            age INTEGER,
            city TEXT
        )
    ''')

    # Insert the transformed data
    cursor.executemany("INSERT INTO users VALUES (?, ?, ?)", transformed_data)
    
    conn.commit()
    conn.close()
    print("Data successfully loaded into my_data.db")

if __name__ == "__main__":
    run_etl()