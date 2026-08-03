import psycopg2

DB_CONFIG = {
    "user": "postgres",
    "password": "4658",
    "host": "127.0.0.1",
    "port": "5432",
    "database": "staj_yeni"
}

def kontrol():
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    print("📊 'cdcurraccdesc' VE 'cdcurracc' İLİŞKİ KONTROLÜ\n" + "="*60)

    # İki tabloyu Foreign Key (curracccode + curracctypecode) üzerinden birleştirip sorguluyoruz
    cursor.execute("""
        SELECT 
            a.curracccode,
            a.curracctypecode,
            d.langcode,
            d.curraccdescription
        FROM cdcurracc a
        INNER JOIN cdcurraccdesc d 
                ON a.curracccode = d.curracccode 
               AND a.curracctypecode = d.curracctypecode
        ORDER BY a.curracccode;
    """)

    rows = cursor.fetchall()

    print(f"{'Cari Kodu':<10} | {'Tip':<5} | {'Dil':<4} | {'Firma Ünvanı (cdcurraccdesc)'}")
    print("-" * 60)
    for r in rows:
        print(f"{r[0]:<10} | {r[1]:<5} | {r[2]:<4} | {r[3]}")

    print(f"\n✅ İlişkili Toplam Kayıt Sayısı: {len(rows)} / 10")

    cursor.close()
    conn.close()

if __name__ == "__main__":
    kontrol()