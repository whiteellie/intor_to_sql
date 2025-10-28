from sqlalchemy import create_engine
from pathlib import Path

# Set project root explicitly
project_root = Path(r"C:\Users\ewhite\github_projects\intro_to_sql")
db_path = project_root / "usgs_data.db"

# Create a local database file
engine = create_engine(f"sqlite:///{db_path}")

# Save the data
df.to_sql("results", engine, if_exists="replace", index=False)
