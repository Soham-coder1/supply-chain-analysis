"""Tiny DuckDB helper shared by analysis.ipynb and app.py."""

from pathlib import Path

import duckdb
import pandas as pd

# Project root directory
BASE_DIR = Path(__file__).resolve().parent

# Files
CSV_FILE = BASE_DIR / "DataCoSupplyChainDataset.csv"
QUERIES_FILE = BASE_DIR / "queries.sql"

# Columns to exclude
_EXCLUDED_COLUMNS = [
    "Customer Email",
    "Customer Fname",
    "Customer Lname",
    "Customer Password",
    "Customer Street",
    "Customer Zipcode",
    "Order Zipcode",
    "Product Image",
    "Product Description",
]


def _load_queries() -> dict[str, str]:
    """Parse queries.sql into {name: sql}."""
    queries = {}
    name = None
    buf = []

    with open(QUERIES_FILE, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip().startswith("-- name:"):
                if name:
                    queries[name] = "".join(buf).strip()
                name = line.split("-- name:", 1)[1].strip()
                buf = []
            elif name is not None:
                buf.append(line)

    if name:
        queries[name] = "".join(buf).strip()

    return queries


_QUERIES = _load_queries()


def get_connection():
    """Create an in-memory DuckDB connection."""

    if not CSV_FILE.exists():
        raise FileNotFoundError(f"CSV file not found:\n{CSV_FILE}")

    con = duckdb.connect(database=":memory:")

    orders = pd.read_csv(
        CSV_FILE,
        encoding="latin-1",
        low_memory=False
    )

    orders = orders.drop(columns=_EXCLUDED_COLUMNS, errors="ignore")

    con.register("orders", orders)

    return con


def run_query(name, con=None, **params):
    """Run a named SQL query."""
    owns_connection = con is None

    if owns_connection:
        con = get_connection()

    sql = _QUERIES[name]

    try:
        if params:
            return con.execute(sql, params).df()
        return con.execute(sql).df()
    finally:
        if owns_connection:
            con.close()


def list_query_names():
    return list(_QUERIES.keys())