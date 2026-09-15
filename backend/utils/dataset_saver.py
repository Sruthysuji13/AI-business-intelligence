import os

def save_processed_dataset(df):

    os.makedirs("processed", exist_ok=True)

    path = os.path.join(

        "processed",

        "processed_dataset.csv"

    )

    df.to_csv(

        path,

        index=False

    )

    return path