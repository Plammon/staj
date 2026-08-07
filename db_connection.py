import os
import pandas as pd
import psycopg2

def execute_postgres_query(sql_query: str) -> pd.DataFrame:
    """
    PostgreSQL veritabanına bağlanır ve SQL sorgusunu çalıştırarak sonucu DataFrame olarak döndürür.
    Çevre değişkenleri tanımlı değilsa varsayılan yerel değerleri kullanır.
    """
    connection = psycopg2.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        port=int(os.environ.get("DB_PORT", "5432")),
        dbname=os.environ.get("DB_NAME", "staj_yeni"),
        user=os.environ.get("DB_USER", "postgres"),
        password=os.environ.get("DB_PASSWORD", "4658")
    )
    
    try:
        df = pd.read_sql_query(sql_query, connection)
        return df
    finally:
        connection.close()