import psycopg2

DB_CONFIG = {
    "user": "postgres",
    "password": "4658",
    "host": "127.0.0.1",
    "port": "5432",
    "database": "staj_yeni"
}

def tablolari_bul():
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    # İçinde 'curracc' veya 'type' geçen ve 'cd' ile başlayan tabloları getir
    cursor.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public' 
          AND (table_name LIKE 'cd%' OR table_name LIKE '%curracc%')
        ORDER BY table_name;
    """)
    tablolar = [row[0] for row in cursor.fetchall()]

    print("🔎 VERİTABANINDAKİ GERÇEK MÜŞTERİ/CARİ VE KOD TABLOLARI:\n" + "="*55)
    for t in tablolar:
        print(f" 📌 {t}")

    cursor.close()
    conn.close()

if __name__ == "__main__":
    tablolari_bul()