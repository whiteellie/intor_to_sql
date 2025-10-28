# intro_to_sql

This project is a hands-on introduction to SQL and database interaction using Python. It demonstrates how to:

- Import large datasets into a SQLite database
- Query the database using SQL commands
- Pull filtered subsets of data into Python with Pandas for analysis
- Combine SQLAlchemy and Pandas for efficient data workflows

## Project Structure

```
intro_to_sql/
├── .gitignore
├── README.md
├── requirements.txt
├── usgs_data.db       # SQLite database (not tracked in Git)
├── scripts/           # Python scripts for querying and analysis
└── notebooks/         # Optional Jupyter notebooks
```

## Getting Started

1. Clone the repository:

```bash
git clone https://github.com/yourusername/intro_to_sql.git
cd intro_to_sql
```

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate the virtual environment:

- **Windows:**  
```bash
.venv\Scripts\activate
```
- **macOS/Linux:**  
```bash
source .venv/bin/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Run scripts in `scripts/` to query the database and analyze data with Pandas.

---

## Notes

- The `usgs_data.db` database is **not included in Git**. You can create it by downloading USGS data and running the import scripts.  
- Use SQL in Python or DBeaver to query large datasets efficiently before loading into Pandas.  

---

## License

This project is for learning purposes.