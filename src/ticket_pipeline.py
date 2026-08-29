import csv
import mysql.connector


def get_db_connection():
    connection = None

    try:
        connection = mysql.connector.connect(
            user="root",
            password="<password>",
            host="localhost",
            port=3306,
            database="ticket_system"
        )
        print("Database connection successful.")

    except mysql.connector.Error as error:
        print("Error while connecting to database:", error)

    return connection


def load_third_party(connection, file_path_csv):
    insert_sql = """
        INSERT INTO sales (
            ticket_id,
            trans_date,
            event_id,
            event_name,
            event_date,
            event_type,
            event_city,
            customer_id,
            price,
            num_tickets
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    rows_loaded = 0
    cursor = connection.cursor()

    try:
        # The supplied CSV has NO header row, so do not skip the first row.
        with open(file_path_csv, mode="r", newline="", encoding="utf-8") as csv_file:
            csv_reader = csv.reader(csv_file)

            for row in csv_reader:
                if not row:
                    continue

                if len(row) != 10:
                    raise ValueError(
                        f"Expected 10 columns, but found {len(row)}: {row}"
                    )

                cursor.execute(insert_sql, (
                    int(row[0]),
                    row[1],
                    int(row[2]),
                    row[3],
                    row[4],
                    row[5],
                    row[6],
                    int(row[7]),
                    float(row[8]),
                    int(row[9])
                ))

                rows_loaded += 1

        connection.commit()
        print(f"{rows_loaded} records loaded successfully.")

    except Exception as error:
        connection.rollback()
        print("Error loading CSV:", error)
        raise

    finally:
        cursor.close()


def query_popular_tickets(connection):
    # The supplied data uses DATE values for trans_date.
    sql_statement = """
        SELECT
            event_name,
            SUM(num_tickets) AS total_tickets_sold
        FROM sales
        WHERE trans_date >= (SELECT DATE_SUB(MAX(trans_date), INTERVAL 1 MONTH)
            FROM sales)
        GROUP BY event_name
        ORDER BY total_tickets_sold DESC
        LIMIT 5;
    """

    cursor = connection.cursor()

    try:
        cursor.execute(sql_statement)
        return cursor.fetchall()

    except mysql.connector.Error as error:
        print("Error executing query:", error)
        return []

    finally:
        cursor.close()


def main():
    csv_file = "data/third_party_sales.csv"

    connection = get_db_connection()

    if connection is None:
        return

    try:
        load_third_party(connection, csv_file)

        records = query_popular_tickets(connection)

        print("\nHere are the most popular tickets in the past month:")

        if not records:
            print("- No ticket sales found for the past month.")
        else:
            for event_name, tickets_sold in records:
                print(f"- {event_name}: {tickets_sold} tickets sold")

    finally:
        connection.close()
        print("\nDatabase connection closed.")


if __name__ == "__main__":
    main()
