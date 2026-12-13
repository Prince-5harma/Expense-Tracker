import os
import mysql.connector
from dotenv import load_dotenv
load_dotenv()

def get_connection():
    connection=mysql.connector.connect(
        host=os.getenv("HOST","localhost"),
        user=os.getenv("USER","root"),
        password=os.getenv("PASSWORD",""),
        database=os.getenv("Database_Name","expense_tracker"),
    )
    return connection
