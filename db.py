import mysql.connector

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="Jithu",
        password="Jithu@2005",  # change this
        database="stake_app"
    )