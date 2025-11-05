import psycopg2 as c
with c.connect(database="PLMInd_dev",
                user="postgres",password="Shri@1008",
                host="localhost",port="5432") as conn:
    print("connection done")
    
