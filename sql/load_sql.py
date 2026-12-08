import pandas as pd
import sqlite3


df = pd.read_csv("dataset/updatedxls.csv")


conn = sqlite3.connect("placement.db")


df.to_sql(
    "placement_data",
    conn,
    if_exists="replace",
    index=False
)

print("Done!")

print(df.columns.tolist())