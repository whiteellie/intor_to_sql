from sqlalchemy import text
import pandas as pd

query = text("""
SELECT MonitoringLocationIdentifier, CharacteristicName, ResultMeasureValue
FROM results
LIMIT 10
""")

# with sqlalchemy
with engine.connect() as conn:
    rows = conn.execute(query).fetchall()

for row in rows:
    print(row)

# with pandas
engine = create_engine("sqlite:///usgs_data.db")

query = text("""
SELECT *
FROM results
WHERE CharacteristicName = 'pH'
LIMIT 10
""")
df = pd.read_sql(query, engine)
print(df.head())

query = text("""
SELECT MonitoringLocationIdentifier, COUNT(*) AS n_samples
FROM results
GROUP BY MonitoringLocationIdentifier
ORDER BY n_samples DESC
LIMIT 5
""")
df = pd.read_sql(query, engine)
print(df.head())

query = text("""
SELECT MonitoringLocationIdentifier,
       AVG(CAST(ResultMeasureValue AS FLOAT)) AS avg_value
FROM results
WHERE CharacteristicName = 'pH'
GROUP BY MonitoringLocationIdentifier
ORDER BY avg_value DESC
LIMIT 10
""")
df = pd.read_sql(query, engine)
print(df.head())