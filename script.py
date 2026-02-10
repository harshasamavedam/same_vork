from time import strftime
import pandas as pd
import sqlalchemy as sa
from dotenv import load_dotenv
import os
from datetime import *

# print("hello")
load_dotenv()


DB_USER=os.getenv("DB_USER")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_HOST=os.getenv("DB_HOST")
DB_PORT=os.getenv("DB_PORT")
DB_NAME=os.getenv("DB_NAME")

la=pd.read_csv(os.getenv('CONTAINER_DATA_PATH'))
DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

def reading_table():
    print("reading_table function called")
    final_data={
        'date': [pd.to_datetime(i).date() for i in la['Date']],

        'amount': [float(i) for i in la['amount']],
        'category': [i for i in la['categorey']],
        'spent_on': [i for i in la['spent_on']]
        }
    
    data=pd.DataFrame(final_data)
    print("Data read successfully!")
    return data

print(f"Attempting to connect to database: {DATABASE_URL}")


try: 
    engine = sa.create_engine(DATABASE_URL)
    data=reading_table()
    try:
        with engine.connect() as connection:
            data.to_sql('expenses', con=connection, if_exists='replace', index=False)
            print("Data inserted successfully!")
    except sa.exc.SQLAlchemyError as e:
        print(f"SQLAlchemy error: {e}")

    except Exception as e:
        print(f"Error inserting data: {e}")

except Exception as e:
    print(f"Connection failed: {e}")
    exit(1)




