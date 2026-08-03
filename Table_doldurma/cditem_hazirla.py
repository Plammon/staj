import psycopg2
import uuid

DB_CONFIG = {
    "user": "postgres",
    "password": "4658",
    "host": "127.0.0.1",
    "port": "5432",
    "database": "staj_yeni"
}

def cditem_hazirla():
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    tablo_adi = "cditem"

    print(f"🧹 '{tablo_adi}' temizleniyor...")
    cursor.execute(f"TRUNCATE TABLE {tablo_adi} CASCADE;")

    # Sütun adı, tipi ve maksimum uzunluğunu veritabanından dinamik çekiyoruz
    cursor.execute(f"""
        SELECT column_name, data_type, character_maximum_length
        FROM information_schema.columns 
        WHERE table_name = '{tablo_adi}'
          AND is_generated = 'NEVER'
        ORDER BY ordinal_position;
    """)
    sutun_bilgileri = cursor.fetchall()

    print(f"🌱 '{tablo_adi}' tablosuna 10 adet temel ürün kodu (ITM001 - ITM010) ekleniyor...")

    for i in range(1, 11):
        urun_kodu = f"ITM{i:03d}"  # ITM001, ITM002 ... ITM010
        satir = {}

        for col_name, data_type, max_len in sutun_bilgileri:
            col_lower = col_name.lower()
            dt_lower = data_type.lower()
            val = None

            # 1. Ana Kilit Sütunlar
            if col_lower == "itemcode":
                val = urun_kodu
            elif col_lower == "itemtypecode":
                val = 1  # 1: Ticari Mal
            elif "company" in col_lower:
                val = 1
            elif "username" in col_lower:
                val = "postgres"

            # 2. Veri Tiplerine Göre Güvenli Atamalar
            elif "uuid" in dt_lower:
                val = str(uuid.uuid4())
            elif any(t in dt_lower for t in ['int', 'numeric', 'double', 'real', 'smallint']):
                val = 1
            elif 'bool' in dt_lower:
                val = False
            elif any(t in dt_lower for t in ['date', 'time', 'timestamp']):
                val = '2026-07-23'
            else:
                val = "TR"

            # 3. KORUMA: Karakter sınırı varsa otomatik kes
            if isinstance(val, str) and max_len is not None:
                val = val[:max_len]

            satir[col_name] = val

        cols = list(satir.keys())
        vals = [satir[k] for k in cols]
        placeholders = ", ".join(["%s"] * len(cols))
        cols_str = ", ".join(cols)

        query = f"INSERT INTO {tablo_adi} ({cols_str}) VALUES ({placeholders});"
        cursor.execute(query, vals)

    conn.commit()
    cursor.close()
    conn.close()

    print(f"🚀 BAŞARILI! '{tablo_adi}' tablosuna 10 adet ürün kaydı yüklendi.")

if __name__ == "__main__":
    cditem_hazirla()