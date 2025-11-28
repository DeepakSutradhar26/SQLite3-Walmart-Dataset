import sqlite3
import csv

conn = sqlite3.connect("myDB.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS TableA(
    origin_warehouse,
    destination_store,
    product,
    on_time,
    product_quantity,
    driver_identifier
)
""")

c.execute("""
CREATE TABLE IF NOT EXISTS TableB(
    shipment_identifier,
    product,
    on_time
)
""")

c.execute("""
CREATE TABLE IF NOT EXISTS TableC(
    shipment_identifier,
    origin_warehouse,
    destination_store,
    driver_identifier
)
""")

with open("shipping_data_0.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        c.execute(
            "INSERT INTO TableA VALUES (?,?,?,?,?,?)", list(row.values())
        )

with open("shipping_data_1.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        c.execute(
            "INSERT INTO TableB VALUES (?,?,?)", list(row.values())
        )

with open("shipping_data_2.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        c.execute(
            "INSERT INTO TableC VALUES (?,?,?,?)", list(row.values())
        )

c.execute("DROP TABLE IF EXISTS FinalTable")

c.execute("""
CREATE TABLE FinalTable AS
SELECT
    A.origin_warehouse,
    A.destination_store,
    A.product,
    A.on_time as A_on_time,
    A.product_quantity,
    A.driver_identifier,
    BC.shipment_identifier,
    BC.on_time as BC_on_time
FROM TableA A
JOIN (
    SELECT
        C.origin_warehouse,
        C.destination_store,
        B.product,
        B.on_time,
        B.shipment_identifier,
        C.driver_identifier
    FROM TableB B
    JOIN TableC C
        ON B.shipment_identifier = C.shipment_identifier     
) BC
ON A.product = BC.product
""")

conn.commit()
conn.close()

