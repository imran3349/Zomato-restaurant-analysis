import re
from pathlib import Path

import duckdb
import pandas as pd

ROOT = Path(__file__).parent
QUERIES_FILE = ROOT / "queries.sql"
_con = None


def get_connection():
    global _con
    if _con is not None:
        return _con

    con = duckdb.connect()
    restaurants = pd.read_csv(ROOT / "data" / "zomato.csv", encoding="latin-1")
    countries = pd.read_excel(ROOT / "data" / "Country-Code.xlsx")
    con.register("restaurants_raw", restaurants)
    con.register("countries_raw", countries)

    con.execute("""
        CREATE TABLE restaurants AS
        SELECT r.*, c.Country AS country_name
        FROM restaurants_raw r
        LEFT JOIN countries_raw c
          ON r."Country Code" = c."Country Code"
    """)

    con.execute("""
        CREATE VIEW restaurants_clean AS
        SELECT
            "Restaurant ID"        AS restaurant_id,
            "Restaurant Name"      AS name,
            City                   AS city,
            country_name,
            Cuisines               AS cuisines,
            "Average Cost for two" AS cost_for_two,
            Currency               AS currency,
            "Price range"          AS price_tier,
            "Has Table booking"    AS has_table_booking,
            "Has Online delivery"  AS has_online_delivery,
            "Aggregate rating"     AS rating,
            Votes                  AS votes
        FROM restaurants
    """)
    _con = con
    return con


def run_query(name, **params):
    """Run a named query from queries.sql and return a DataFrame."""
    text = QUERIES_FILE.read_text(encoding="utf-8")
    parts = re.split(r"^-- name:\s*(\w+)\s*$", text, flags=re.M)
    queries = dict(zip(parts[1::2], parts[2::2]))
    if name not in queries:
        raise KeyError(f"No query named '{name}' in queries.sql")
    return get_connection().execute(queries[name], params or None).df()


if __name__ == "__main__":
    print(run_query("top_cities"))
    print(run_query("price_correlation"))