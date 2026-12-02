import pandas as pd
import os

#Function for ingesting csv and excel file with error and exception handling.
def ingest_file(file_path):
    ext = os.path.splitext(file_path)[1].lower()

    try:
        if ext == '.csv':
           df = pd.read_csv(file_path)
        elif ext in ('.xls', '.xlsx'):
           df = pd.read_excel(file_path)
        else:
            raise ValueError(f"File type not supported: {ext}")
    except Exception as e:
        raise RuntimeError(f"Error reading file: {e}")

    return df

#csv1 = ingest_file('data/01_raw_staging/CSV/Sample - Superstore_[csv-1].xls')
#print(csv1.head())


