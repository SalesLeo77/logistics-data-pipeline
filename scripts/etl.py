import pandas as pd
import sqlite3

# =========================
# EXTRACT
# =========================
df = pd.read_csv("../data/raw_shipments.csv")

print("Dados brutos:")
print(df.head())

# =========================
# TRANSFORM
# =========================

# Converter datas
date_columns = ["shipment_date", "delivery_date", "promised_date"]

for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce")

# Remover registros sem shipment_id
df = df.dropna(subset=["shipment_id"])

# Garantir tipo numérico
df["freight_cost"] = pd.to_numeric(df["freight_cost"], errors="coerce")

# Criar coluna atraso
df["is_late"] = df["delivery_date"] > df["promised_date"]

print("\nDados tratados:")
print(df.head())

# =========================
# LOAD
# =========================

conn = sqlite3.connect("../logistics.db")

df.to_sql("shipments", conn, if_exists="replace", index=False)

conn.close()

print("\nPipeline executado com sucesso!")
