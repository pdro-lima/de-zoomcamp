import sys
print("arguments", sys.argv)

day = int(sys.argv[1])
print(f"Running pipeline for day {day}")

import pandas as pd

df = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
print(df.head())

# path output_pipeline pra teste de ligar a pasta do container a pasta local com -v.

from pathlib import Path

dir_saida = Path("./output_pipeline")
dir_saida.mkdir(exist_ok=True)

df.to_parquet(dir_saida / f"output_day_{day}.parquet")

