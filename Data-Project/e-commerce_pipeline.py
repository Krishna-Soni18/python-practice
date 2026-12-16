import sqlite3

DB_NAME = "interactive_ecommerce.db"


# ==========================================
# 1. SETUP DATABASE & INITIAL DATA
# ==========================================
def initialize_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS staging_orders (
            order_id TEXT,
            customer_name TEXT,
            city TEXT,
            product TEXT,
            amount REAL,
            status TEXT
        )
    """)

    # Insert sample starting data ONLY if table is empty
    cursor.execute("SELECT COUNT(*) FROM staging_orders")
    if cursor.fetchone()[0] == 0:
        initial_rows = [
            ("ORD001", "Rohan Shah", "Ahmedabad", "Wireless Mouse", 799, "DELIVERED"),
            ("ORD002", "Priya Patel", "Mumbai", "Mechanical Keyboard", 2499, "DELIVERED"),
            ("ORD003", "Amit Verma", "", "USB-C Hub", 1200, "DELIVERED")
        ]
        cursor.executemany("INSERT INTO staging_orders VALUES (?, ?, ?, ?, ?, ?)", initial_rows)
        conn.commit()

    conn.close()


# ==========================================
# 2. USER INPUT: ADD NEW ORDER (APP SIMULATION)
# ==========================================
def add_order_from_user():
    print("\n--- ENTER NEW E-COMMERCE ORDER ---")
    order_id = input("Order ID (e.g., ORD004): ").strip()
    customer_name = input("Customer Name: ").strip()
    city = input("City (leave blank to test NULL handling): ").strip()
    product = input("Product Name: ").strip()

    # Safe number input check
    while True:
        try:
            amount = float(input("Amount in INR (try negative to test filter): ").strip())
            break
        except ValueError:
            print("   Please enter a valid number for amount!")

    status = input("Status (DELIVERED / CANCELLED / RETURNED): ").strip().upper()

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO staging_orders VALUES (?, ?, ?, ?, ?, ?)",
        (order_id, customer_name, city, product, amount, status)
    )
    conn.commit()
    conn.close()
    print(f"\n[Success] Order '{order_id}' added to raw staging table!")


# ==========================================
# 3. SQL PIPELINE: CLEAN & UPDATE REPORTS
# ==========================================
def run_sql_pipeline():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Clean Fact Table (Removes duplicates, fixes blank city, filters negative amount)
    cursor.execute("DROP TABLE IF EXISTS fact_clean_orders")
    cursor.execute("""
        CREATE TABLE fact_clean_orders AS
        WITH deduplicated AS (
            SELECT
                UPPER(TRIM(order_id)) AS order_id,
                TRIM(customer_name) AS customer_name,
                CASE
                    WHEN city IS NULL OR TRIM(city) = '' THEN 'UNKNOWN'
                    ELSE UPPER(TRIM(city))
                END AS clean_city,
                TRIM(product) AS product,
                amount,
                UPPER(TRIM(status)) AS order_status,
                ROW_NUMBER() OVER (PARTITION BY UPPER(TRIM(order_id)) ORDER BY rowid DESC) AS rn
            FROM staging_orders
            WHERE amount > 0
        )
        SELECT order_id, customer_name, clean_city AS city, product, amount, order_status
        FROM deduplicated
        WHERE rn = 1;
    """)

    # Analyst Revenue Mart
    cursor.execute("DROP TABLE IF EXISTS mart_city_revenue")
    cursor.execute("""
        CREATE TABLE mart_city_revenue AS
        SELECT
            city,
            COUNT(order_id) AS total_delivered_orders,
            SUM(amount) AS total_revenue_inr,
            ROUND(AVG(amount), 2) AS avg_order_value
        FROM fact_clean_orders
        WHERE order_status = 'DELIVERED'
        GROUP BY city
        ORDER BY total_revenue_inr DESC;
    """)

    conn.commit()

    print("\n=== UPDATED CLEAN ORDERS (fact_clean_orders) ===")
    cursor.execute("SELECT * FROM fact_clean_orders")
    for row in cursor.fetchall():
        print(row)

    print("\n=== UPDATED ANALYST REVENUE REPORT (mart_city_revenue) ===")
    cursor.execute("SELECT * FROM mart_city_revenue")
    for row in cursor.fetchall():
        print(row)

    conn.close()


# ==========================================
# MAIN MENU LOOP
# ==========================================
if __name__ == "__main__":
    initialize_database()
    run_sql_pipeline()

    while True:
        choice = input("\nDo you want to add a new order? (yes/no): ").strip().lower()
        if choice in ["yes", "y"]:
            add_order_from_user()
            run_sql_pipeline()
        elif choice in ["no", "n"]:
            print("Pipeline closed. All data saved in 'interactive_ecommerce.db'!")
            break
        else:
            print("Please type 'yes' or 'no'.")
