import pandas as pd #importa a biblioteca pandas
from data.config import SHEET_ID #importa uma variável chamada SHEET_ID de config.py 

def get_data(): #cria uma função chamada get_data

    url = (
        f"https://docs.google.com/spreadsheets/d/"
        f"{SHEET_ID}/export?format=csv"
    )

    return pd.read_csv(url)
