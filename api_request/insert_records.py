from api_request import mock_datafetch
import psycopg2


def connect_to_db():
    print("Connecting to Postgresql database")
    try:
        conn = psycopg2.connect(
            host='localhost',
            port=5000,
            dbname="db",
            user="db_user",
            password="db_password"
        )
        return conn
    except psycopg2.errors as e:
        print(f"Database connection failed: {e}")
        raise



def create_table(conn):
    print("Creating table if not exist...")

    try:
        
        cursor = conn.cursor()
        cursor.execute("""

            CREATE SCHEMA IF NOT EXISTS dev;
            CREATE TABLE IF NOT EXISTS dev.raw_weather_data (
                       id SERIAL PRIMARY KEY,
                       city TEXT,
                       temperature FLOAT,
                       weather_description TEXT,
                       wind_speed TEXT,
                       time TIMESTAMP,
                       inserted_at TIMESTAMP DEFAULT NOW(),
                       utc_offset TEXT
                       ) ;

            """)
        conn.commit()
        print("Table was created")
    except psycopg2.errors as e:
        print(f"Failed to create table: {e}")
        raise




def insert_data(conn, data):
    print("Inserting data into the database")

    try:
        weather = data['current']
        location = data['location']

        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO dev.raw_weather_data (
                       city,
                       temperature,
                       weather_description,
                       wind_speed,
                       time,
                       inserted_at,
                       utc_offset
                       ) VALUES (%s, %s, %s,%s, %s, NOW(), %s)

            """, (
                location['name'],
                weather['temperature'],
                weather['weather_descriptions'][0],
                weather['wind_speed'],
                location['localtime'],
                location['utc_offset']

            ))
        
        conn.commit()
        print("Data successfully inserted")

    except psycopg2.errors as e:
        print(f"An error occured while inserting data into the database : {e}")
        raise



def main():
    try:
        conn = connect_to_db()
        create_table(conn)
        data = mock_datafetch()
        insert_data(conn, data)
    except Exception as e:
        print("An error occured during execution: {e}")
        raise
    finally:
        if 'conn' in locals():
            conn.close()
            print("Database connection closed.")


 
