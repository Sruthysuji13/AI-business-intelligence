import os
import pandas as pd # type: ignore


UPLOAD_FOLDER = "uploads"


def load_latest_dataset():

    files = os.listdir(UPLOAD_FOLDER)

    if not files:
        raise Exception("No dataset uploaded.")

    latest_file = max(
        [os.path.join(UPLOAD_FOLDER, f) for f in files],
        key=os.path.getctime
    )

    extension = os.path.splitext(latest_file)[1].lower()

    if extension == ".csv":

        # Try UTF-8 first
        try:
            df = pd.read_csv(latest_file)

        # If exported from Excel
        except UnicodeDecodeError:

            try:
                df = pd.read_csv(latest_file, encoding="latin1")

            except Exception:
                df = pd.read_csv(latest_file, encoding="cp1252")

    elif extension in [".xlsx", ".xls"]:

        df = pd.read_excel(latest_file)

    else:

        raise Exception(f"Unsupported file type: {extension}")

    return df, os.path.basename(latest_file)