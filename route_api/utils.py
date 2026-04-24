import pandas as pd
import os

def load_fuel_data():
    file_path = os.path.join(os.path.dirname(__file__), 'fuel_prices.csv')
    df = pd.read_csv(file_path)

    df = df.rename(columns={
        "OPIS Truckstop ID": "id",
        "Truckstop Name": "name",
        "Address": "address",
        "City": "city",
        "State": "state",
        "Retail Price": "price"
    })

    return df