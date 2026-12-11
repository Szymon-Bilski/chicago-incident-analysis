import sqlite3

import pandas as pd

base_url = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBMDeveloperSkillsNetwork-DB0201EN-SkillsNetwork/labs/"
    "FinalModule_Coursera_V5/data/"
)

tables = {
    "CENSUS_DATA": "ChicagoCensusData.csv",
    "CHICAGO_PUBLIC_SCHOOLS": "ChicagoPublicSchools.csv",
    "CHICAGO_CRIME_DATA": "ChicagoCrimeData.csv",
}

with sqlite3.connect("FinalDB.db") as con:
    for table, filename in tables.items():
        data = pd.read_csv(base_url + filename)
        data.to_sql(table, con, if_exists="replace", index=False)
        print(f"{table}: {len(data)} rows loaded")

        