
import pandas as pd

def to_dataframe(data):


    records = []

    for i in data:

        if i['metal'] == 'XAU' and i['currency'] == 'USD':

            record = {
                'datetime': i['datetime'],
                'metal': i['metal'],
                'currency': i['currency'],
                'price': i['price'],
                'unit': i['unit'],
                'open_price': i['open_price'],
                'high_price': i['high_price'],
                'low_price': i['low_price']
            }

            records.append(record)

    return pd.DataFrame(records)


def export_csv(df: pd.DataFrame, path: str) -> None:
    df.to_csv(path, index=False, encoding="utf-8")
