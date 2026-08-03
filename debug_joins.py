import psycopg2

DB_CONFIG = {
    "dbname": "staj_yeni",
    "user": "postgres",
    "password": "4658",  # Kendi PostgreSQL şifreniz
    "host": "localhost",
    "port": "5432"
}

try:
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    
    # 1. cdwarehouse tablosundaki ilk kaydın kodunu 'WH001' yapıyoruz
    cur.execute("""
        UPDATE cdwarehouse 
        SET warehousecode = 'WH001' 
        WHERE ctid IN (SELECT ctid FROM cdwarehouse LIMIT 1);
    """)
    
    # 2. cdwarehousedesc tablosundaki ilk tanımı 'WH001' / 'Ana Depo (Merkez)' yapıyoruz
    cur.execute("""
        UPDATE cdwarehousedesc 
        SET warehousecode = 'WH001', warehousedescription = 'Ana Depo (Merkez)' 
        WHERE ctid IN (SELECT ctid FROM cdwarehousedesc LIMIT 1);
    """)
    
    conn.commit()
    cur.close()
    conn.close()
    print("✅ Depo kodları başarıyla güncellendi! 'WH001' -> 'Ana Depo (Merkez)' eşleşmesi sağlandı.")

except Exception as e:
    print(f"❌ HATA: {str(e)}")