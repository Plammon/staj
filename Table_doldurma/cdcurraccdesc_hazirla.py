import psycopg2
import uuid

DB_CONFIG = {
    "user": "postgres",
    "password": "4658",
    "host": "127.0.0.1",
    "port": "5432",
    "database": "staj_yeni"
}

def cdcurraccdesc_hazirla():
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    tablo_adi = "cdcurraccdesc"

    print(f"🧹 '{tablo_adi}' temizleniyor...")
    cursor.execute(f"TRUNCATE TABLE {tablo_adi} CASCADE;")

    # Sütun adı, tipi ve MAXIMUM UZUNLUĞUNU veritabanından dinamik sorguluyoruz
    cursor.execute(f"""
        SELECT column_name, data_type, character_maximum_length
        FROM information_schema.columns 
        WHERE table_name = '{tablo_adi}'
          AND is_generated = 'NEVER'
        ORDER BY ordinal_position;
    """)
    sutun_bilgileri = cursor.fetchall()

    # Adım 1'deki CARI001 - CARI010 Kodlarıyla %100 Uyumlu Ünvan Listesi
    kobi_unvanlari = [
        "Keçiören Ticaret A.Ş.",
        "Çankaya Lojistik Ltd.",
        "Yenimahalle Gıda A.Ş.",
        "Marmara Teknoloji A.Ş.",
        "Ege Danışmanlık Ltd.",
        "Anadolu Tekstil Sanayi",
        "Akdeniz Dağıtım Ltd.",
        "Karadeniz Enerji A.Ş.",
        "Başkent Makine Sanayi",
        "Atılım Yazılım A.Ş."
    ]

    print(f"🌱 '{tablo_adi}' tablosuna 'cdcurracc' ile %100 uyumlu 10 ünvan ekleniyor...")

    for i, unvan in enumerate(kobi_unvanlari, start=1):
        cari_kodu = f"CARI{i:03d}"
        satir = {}

        for col_name, data_type, max_len in sutun_bilgileri:
            col_lower = col_name.lower()
            dt_lower = data_type.lower()
            val = None

            # 1. Doğrudan Nokta Atışı Eşleşmeler
            if col_lower == "curracccode":
                val = cari_kodu
            elif col_lower == "curracctypecode":
                val = 1
            elif "description" in col_lower or col_lower == "curraccdescription":
                val = unvan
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

            # 3. KESİN KORUMA: Karakter sınırı varsa otomatik kırp!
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

    print(f"🚀 BAŞARILI! '{tablo_adi}' tablosu 10 KOBİ ünvanıyla eksiksiz bağlandı.")

if __name__ == "__main__":
    cdcurraccdesc_hazirla()