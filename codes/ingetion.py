from dataclean import clean_main
import sqlalchemy as sa
from dotenv import load_dotenv
import os 

load_dotenv()


DB_USER=os.getenv("DB_USER")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_HOST=os.getenv("DB_HOST")
DB_PORT=os.getenv("DB_PORT")
DB_NAME=os.getenv("DB_NAME")

DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"



try: 
    engine = sa.create_engine(DATABASE_URL)
    data=clean_main()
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