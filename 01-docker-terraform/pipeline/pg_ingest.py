# %%
import pandas as pd
from sqlalchemy import create_engine
from tqdm import tqdm
import click

# %%
dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}

parse_dates = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime"
]

# %%
@click.command()
@click.option("--ano", default=2021, type=int, show_default=True)
@click.option("--mes", default=1, type=int, show_default=True)
@click.option("--usuario", default='root', show_default=True)
@click.option("--senha", default='root', show_default=True)
@click.option("--db", default='ny_taxi', show_default=True)
@click.option("--tabela", default=f'yellow_taxi_data', show_default=True)
@click.option("--host", default='localhost', show_default=True)
@click.option("--porta", default=5432, show_default=True)

def main(ano, mes, usuario, senha, db, tabela, host, porta):

    url = f"https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/yellow_tripdata_{ano}-{format(mes, "02d")}.csv.gz"
    engine = create_engine(f"postgresql+psycopg://{usuario}:{senha}@{host}:{porta}/{db}")

    parse_dfs = pd.read_csv(url, chunksize=100000, dtype=dtype, parse_dates=parse_dates)
    first = True
    for chunk in tqdm(parse_dfs):

        if first:
            chunk.head(0).to_sql(name=tabela, con=engine, index=False, if_exists='replace')
            first = False

        chunk.to_sql(name=tabela, con=engine, index=False, if_exists='append')


if __name__ == "__main__":
    main()
