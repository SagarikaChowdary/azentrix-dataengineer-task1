from sqlalchemy import create_engine

DB_PATH = "sqlite:///database/etl.db"

def load_data(df):

    print("Loading data into SQLite...")

    engine = create_engine(DB_PATH)

    df.to_sql(
        "india_population",
        engine,
        if_exists="replace",
        index=False
    )

    return len(df)