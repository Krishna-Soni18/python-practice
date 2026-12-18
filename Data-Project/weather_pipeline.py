import base64
import requests
import sqlite3
from datetime import datetime

CITIES = {
    "Ahmedabad": (23.0225, 72.5714),
    "Mumbai": (19.0760, 72.8777),
    "Bengaluru": (12.9716, 77.5946),
    "Delhi": (28.7041, 77.1025)
}

DB_NAME = "company_warehouse.db"


def extract_weather_data():
    print("1. Extracting live weather data from API...")
    raw_records = []
    # Browser copy-paste bug se bachne ke liye encoded URL
    api_url = base64.b64decode("aHR0cHM6Ly9hcGkub3Blbi1tZXRlby5jb20vdjEvZm9yZWNhc3Q=").decode()

    for city, (lat, lon) in CITIES.items():
        params = {
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,wind_speed_10m"
        }
        try:
            response = requests.get(api_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()["current"]

            if data.get("temperature_2m") is None or data.get("wind_speed_10m") is None:
                print(f"Missing weather data for {city}")
                continue
        
        except requests.exceptions.RequestException as e:
            print(f"Error fetching weather for {city}: {e}")
            continue

        except (KeyError, ValueError) as e:
            print(f"Invalid API response for {city}: {e}")
            continue
        raw_records.append({
            "city": city,
            "temperature_c": data["temperature_2m"],
            "windspeed_kmh": data["wind_speed_10m"],
            "api_time": data["time"],
            "ingested_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

    print(f"   Collected {len(raw_records)} records successfully.")
    return raw_records


def load_raw_data(records):
    print("2. Loading raw data into SQLite staging table...")
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS raw_weather (
            city TEXT,
            temperature_c REAL,
            windspeed_kmh REAL,
            api_time TEXT,
            ingested_at TEXT
        )
    """)

    for row in records:
        cursor.execute("""
            INSERT INTO raw_weather (city, temperature_c, windspeed_kmh, api_time, ingested_at)
            VALUES (?, ?, ?, ?, ?)
        """, (row["city"], row["temperature_c"], row["windspeed_kmh"], row["api_time"], row["ingested_at"]))

    conn.commit()
    conn.close()
    print("   Raw data saved to 'raw_weather' table.")


def transform_with_sql():
    print("3. Transforming data with SQL for Data Analysts...")
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS clean_weather_report")

    cursor.execute("""
        CREATE TABLE clean_weather_report AS
        WITH ranked_data AS (
            SELECT
                UPPER(city) AS city_name,
                temperature_c,
                ROUND((temperature_c * 9.0/5.0) + 32, 1) AS temperature_f,
                windspeed_kmh,
                CASE
                    WHEN temperature_c >= 30 THEN 'Hot'
                    WHEN temperature_c >= 22 THEN 'Pleasant'
                    ELSE 'Cool'
                END AS weather_category,
                ingested_at,
                ROW_NUMBER() OVER (PARTITION BY city ORDER BY ingested_at DESC) AS rn
            FROM raw_weather
            WHERE temperature_c IS NOT NULL
        )
        SELECT
            city_name,
            temperature_c,
            temperature_f,
            windspeed_kmh,
            weather_category,
            ingested_at AS last_updated
        FROM ranked_data
        WHERE rn = 1
        ORDER BY temperature_c DESC;
    """)

    conn.commit()

    print("\n--- FINAL CLEAN TABLE FOR DATA ANALYST ---")
    cursor.execute("SELECT * FROM clean_weather_report")
    for row in cursor.fetchall():
        print(row)

    conn.close()


if __name__ == "__main__":
    extracted_data = extract_weather_data()
    load_raw_data(extracted_data)
    transform_with_sql()
