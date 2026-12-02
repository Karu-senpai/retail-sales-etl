import pandas as pd
import numpy as np
from ingest import ingest_file

#Data Validation 
csv1 = ingest_file('data/01_raw_staging/CSV/Sample - Superstore_[csv-1].xls')
csv2 = ingest_file('data/01_raw_staging/CSV/SampleSuperstore_[csv-2].csv')
csv3 = ingest_file('data/01_raw_staging/CSV/train_[csv-3].csv')
xls1 = ingest_file('data/01_raw_staging/XLS/Superstore_[excel-1].xlsx')
xls2 = ingest_file('data/01_raw_staging/XLS/Superstore_Supermarket_[excel-2].xlsx')
xls3 = ingest_file('data/01_raw_staging/XLS/Uncleaned Sample Superstore_[excel-3].xlsx')

sources = [csv1, csv2, csv3, xls1, xls2, xls3]

#Combine all dataframe; stack vertically
merged_df = pd.concat(sources, axis=0, ignore_index=True)

#Create an additional column indicating the file where the row came from
merged_df = pd.concat(sources, keys=['csv1', 'csv2', 'csv3', 'xls1', 'xls2', 'xls3'])
merged_df = merged_df.reset_index(level=0).rename(columns={'level_0': 'from_file'})

#Data Cleaning / Transformation for valid sources
def transform_sales_data(df):
#Columns / Headers part - Clean column names, remove leading and trailing whitespaces; remove spacial chars; remove and rename specific column
    df.columns.replace(r'[^a-zA-Z0-9/ ]', '', regex=True)
    df.columns = df.columns.str.strip()
    df.columns = df.columns.str.lower()
    df.columns = df.columns.str.replace(' ', '_')
    df.columns = df.columns.str.replace('-', '_')
    #Delete columns existing only in xls2 (manufacturer	number_of_records	profit_ratio)
    columns_to_drop = ['manufacturer', 'number_of_records', 'profit_ratio']
    df = df.drop(columns=columns_to_drop)
    #df = df.rename(columns={'sub-category':'sub_category'})
    print(df.head())

#Values part - Clean values, lower case; remove leading and trailing whitespaces; remove spacial chars
    #Make a list for columns to be cleaned:
    columns_to_clean = ['ship_mode', 'segment', 'country', 'city', 'state', 'postal_code', 'region', 'category', 'sub-category', 'sales', 'profit']
    for col in columns_to_clean:
        df = df.replace(r'[^a-zA-Z0-9 ]', '', regex=True)
        df = df.map(lambda x: x.strip() if isinstance(x, str) else x)
    #remove preceding ' in some values of sales column
    # df = df['sales'].replace("'", "")
    # Replace missing values with np.nan
    df = df.fillna(value=np.nan)     
    # Remove duplicate records
    df = df.drop_duplicates()        
    # Convert column to Datetime
    #print(df[df['order_date'].astype(str) == '08112017'])
    #df = df['order_date'] = pd.to_datetime(df['order_date'], format='%Y-%m-%d')
    #df = df['ship_date'] = pd.to_datetime(df['ship_date']).dt.strftime('%Y-%m-%d')
    
    return df

merged_valid_df = transform_sales_data(merged_df)
#move the new column to the most right
col = merged_valid_df.pop('from_file')
merged_valid_df['from_file'] = col

#Show top 5 rows of dataframe
#merged_df.head()
#merged_valid_df.info()
#print(merged_df.describe())
#print(merged_df.shape)

merged_valid_df.to_csv('data/02_processed_output/cleaned_data_2.csv', index=False)
