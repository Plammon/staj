import psycopg2
import uuid

DB_CONFIG = {
    "user": "postgres",
    "password": "4658",
    "host": "127.0.0.1",
    "port": "5432",
    "database": "staj_yeni"
}

def cditemdesc_hazirla():
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    tablo_adi = "cditemdesc"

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

    # ITM001 - ITM010 Kodlarıyla %100 Uyumlu Ürün İsimleri
    urun_isimleri = [
        "Kârlılık Analiz Yazılımı",
        "Organik Sızma Zeytinyağı",
        "Sürdürülebilirlik Raporlama Aracı",
        "Endüstriyel Rulman Seti",
        "ERP Mimarisi Eğitim Seti",
        "Akıllı Tarım Sensör Kiti",
        "Otomatik Vana Komponenti",
        "Bulut Sunucu Lisansı",
        "Lojistik Takip Modülü",
        "Güneş Paneli Konnektörü"
    ]

    print(f"🌱 '{tablo_adi}' tablosuna 'cditem' ile %100 uyumlu 10 ürün adı ekleniyor...")

    for i, urun_adi in enumerate(urun_isimleri, start=1):
        urun_kodu = f"ITM{i:03d}"
        satir = {}

        for col_name, data_type, max_len in sutun_bilgileri:
            col_lower = col_name.lower()
            dt_lower = data_type.lower()
            val = None

            # 1. Ana Kilit Sütunlar
            if col_lower == "itemcode":
                val = urun_kodu
            elif col_lower == "itemtypecode":
                val = 1
            elif "description" in col_lower or col_lower == "itemdescription":
                val = urun_adi
            elif col_lower in ["langcode", "datalanguagecode"]:
                val = "TR"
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

    print(f"🚀 BAŞARILI! '{tablo_adi}' tablosu 10 ürün ismiyle eksiksiz bağlandı.")

if __name__ == "__main__":
    cditemdesc_hazirla()