import os
from dotenv import load_dotenv
from supabase import create_client, Client

def get_client() -> Client:
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")
    if not url or not key:
        raise RuntimeError("Missing SUPABASE_URL or SUPABASE_KEY in .env")
    return create_client(url, key)

def main():
    # Load .env BEFORE reading any env vars
    load_dotenv()

    table = os.getenv("SUPABASE_TABLE", "fishing_catches")  # default to your real table
    supabase = get_client()

    # Basic SELECT * LIMIT 5
    response = supabase.table(table).select("*").limit(5).execute()
    rows = response.data or []

    print(f"Fetched {len(rows)} row(s) from `{table}`:")
    for row in rows:
        print(row)

if __name__ == "__main__":
    main()