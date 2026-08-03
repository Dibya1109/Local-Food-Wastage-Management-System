import pandas as pd
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="DibyaSQL@0911",
    database="food_wastage_db"
)

cursor = conn.cursor()

path = "C:/personal/Labmentix/Local Food Wastage Management System/"

# Import providers
df = pd.read_csv(path + "providers_data.csv")
for _, row in df.iterrows():
    cursor.execute("INSERT IGNORE INTO providers VALUES (%s,%s,%s,%s,%s,%s)",
                   tuple(row))

# Import receivers
df = pd.read_csv(path + "receivers_data.csv")
for _, row in df.iterrows():
    cursor.execute("INSERT IGNORE INTO receivers VALUES (%s,%s,%s,%s,%s)",
                   tuple(row))

# Import food_listings with correct date format
df = pd.read_csv(path + "food_listings_data.csv")
df['Expiry_Date'] = pd.to_datetime(df['Expiry_Date']).dt.strftime('%Y-%m-%d')
for _, row in df.iterrows():
    cursor.execute("INSERT IGNORE INTO food_listings VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                   tuple(row))

# Import claims
df = pd.read_csv(path + "claims_data.csv")
for _, row in df.iterrows():
    cursor.execute("INSERT IGNORE INTO claims VALUES (%s,%s,%s,%s,%s)",
                   tuple(row))

conn.commit()
cursor.close()
conn.close()
print("✅ All data imported successfully!")