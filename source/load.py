import psycopg2
import pandas as pd
from sqlalchemy import create_engine

# establish connections
conn_string = 'postgresql+psycopg2://admin:admin123@127.0.0.1/superstore_db'

db = create_engine(conn_string)
conn = db.connect()
conn1 = psycopg2.connect(
  database="superstore_db",
  user='admin', 
  password='admin123', 
  host='127.0.0.1', 
  port= '5432'
)

conn1.autocommit = True
cursor = conn1.cursor()

# drop table if it already exists
cursor.execute('drop table if exists cleaned_sales_table')

sql = '''CREATE TABLE cleaned_sales_table(
    row_id INTEGER,
    order_id VARCHAR(20),
    order_date TIMESTAMP,
    ship_date TIMESTAMP,
    ship_mode VARCHAR(50),
    customer_id VARCHAR(20),
    customer_name VARCHAR(100),
    segment VARCHAR(50),
    country VARCHAR(100),
    city VARCHAR(100),
    state VARCHAR(100),
    postal_code VARCHAR(20),
    region VARCHAR(50),
    product_id VARCHAR(30),
    category VARCHAR(50),
    sub_category VARCHAR(50),
    product_name TEXT,
    sales NUMERIC(12,2),
    quantity INTEGER,
    discount NUMERIC(5,2),
    profit NUMERIC(12,4),
    from_file VARCHAR(50))
    ;'''

cursor.execute(sql)

# import the csv file to create a dataframe
data = pd.read_csv("data/02_processed_output/cleaned_data_2.csv")

data = data[['row_id','order_id','order_date','ship_date','ship_mode','customer_id','customer_name','segment','country','city','state','postal_code','region','product_id','category','sub_category','product_name','sales','quantity','discount','profit','from_file',
]]
# Create DataFrame
print(data)

# converting data to sql
data.to_sql('cleaned_sales_table', conn, if_exists= 'replace')

# fetching all rows
sql1='''select * from cleaned_sales_table;'''
cursor.execute(sql1)
for i in cursor.fetchall():
    print(i)

conn1.commit()
conn1.close()