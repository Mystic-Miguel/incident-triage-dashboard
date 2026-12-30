import pandas as pd


def load_csv(upload):
    """Read an uploaded CSV, treating a blank file as an empty table."""
    try:
        return pd.read_csv(upload)
    except pd.errors.EmptyDataError:
        return pd.DataFrame()
