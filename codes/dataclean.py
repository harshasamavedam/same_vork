import pandas as pd 
from datapull import main


def numarical_columns(df,i):
    series = pd.Series(df) 
    l1 = pd.to_numeric(series, errors='coerce')
    l1=l1.fillna(0).astype(float)
    return l1

def clean_main():
    main_df=main()
    print("main_df before")
    print(main_df.info())
    numarical=["amount"]
    string =["categorey","spent_on"]
    if main_df is not None: 
        main_df["Date"]=pd.to_datetime(main_df['Date'], format='%d/%m/%Y')
        for i in numarical:
            main_df[i]=numarical_columns(main_df[i],i)
        for i in string:
            main_df[i]=main_df[i].astype(str)
    print("main_df after cleaning")
    main_df.info()
    return main_df



if __name__=="__main__":
    clean_main()


        
