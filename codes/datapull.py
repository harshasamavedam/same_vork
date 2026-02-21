import pandas  as p 
from dotenv import load_dotenv
import os

load_dotenv() #loading env file  


import os

def check_file():
    try:
        # This will raise a KeyError if "file_url" doesn't exist
        file_url = os.environ["file_url"]
        return file_url
    except KeyError:
        print("Error: The environment variable 'file_url' is missing!")

def schema(url): 
    print("checking url")
    df=p.read_csv(url)
    return df


def main():
    print("entered")
    url=check_file()
    df=schema(url)
    return df

if __name__=="__main__":
    print(main())