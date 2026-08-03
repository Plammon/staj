import psycopg2

DB_CONFIG = {
    "user": "postgres",
    "password": "4658",
    "host": "127.0.0.1",
    "port": "5432",
    "database": "staj_yeni"
}

def dinamik_guvenli_ekle(cursor, tablo_adi, veri_listesi):
    """
    Tablodaki tüm zorunlu (NOT NULL) sütunları PostgreSQL şemasından dinamik okur.
    Eksik kalan alanları otomatik varsayılan değerlerle tamamlayıp hatasız ekler.
    """
    # 1. Zorunlu (NOT NULL ve Default'u olmayan) sütunları çek
    cursor.execute(f"""
        SELECT column_name, data_type 
        FROM information_schema.columns 
        WHERE table_name = '{tablo_adi}' 
          AND is_nullable = 'NO' 
          AND column_default IS NULL;
    """)
    zorunlu_sutunlar = cursor.fetchall()

    for satir in veri_listesi:
        # Eksik zorunlu sütunları otomatik doldur
        for col_name, data_type in zorunlu_sutunlar:
            if col_name not in satir:
                if any(t in data_type for t in ['int', 'numeric', 'double', 'real']):
                    satir[col_name] = 1
                elif 'bool' in data_type:
                    satir[col_name] = False
                elif any(t in data_type for t in ['date', 'time']):
                    satir[col_name] = '2026-07-23'
                else:
                    satir[col_name] = '1'
        
        # SQL Sorgusunu Oluştur
        sutunlar = list(satir.keys())
        degerler = [satir[k] for k in sutunlar]
        placeholders = ", ".join(["%s"] * len(sutunlar))
        sutun_str = ", ".join(sutunlar)
        
        query = f"INSERT INTO {tablo_adi} ({sutun_str}) VALUES ({placeholders}) ON CONFLICT DO NOTHING;"
        cursor.execute(query, degerler)


def hatasiz_sandbox_kur():
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    print("🧹 Tablolar temizleniyor...")
    tables = ["trstock", "cdcurraccdesc", "cdcurracc", "cdoffice", "cditemdesc", "cditem"]
    for t in tables:
        try:
            cursor.execute(f"TRUNCATE TABLE {t} CASCADE;")
        except Exception:
            conn.rollback()

    print("🌱 B2B Temel Tablolarına Dinamik Örnek Veriler Yükleniyor...\n")

    # 1. cdoffice
    dinamik_guvenli_ekle(cursor, "cdoffice", [
        {"officecode": "OF001", "companycode": 1}
    ])

    # 2. cdcurracc
    dinamik_guvenli_ekle(cursor, "cdcurracc", [
        {"curracccode": "CARI001", "curracctypecode": 1, "companycode": 1, "officecode": "OF001"},
        {"curracccode": "CARI002", "curracctypecode": 1, "companycode": 1, "officecode": "OF001"},
        {"curracccode": "CARI003", "curracctypecode": 1, "companycode": 1, "officecode": "OF001"},
        {"curracccode": "CARI004", "curracctypecode": 1, "companycode": 1, "officecode": "OF001"},
        {"curracccode": "CARI005", "curracctypecode": 1, "companycode": 1, "officecode": "OF001"}
    ])

    # 3. cdcurraccdesc
    dinamik_guvenli_ekle(cursor, "cdcurraccdesc", [
        {"curracccode": "CARI001", "curraccdescription": "Keçiören Ticaret A.Ş.", "langcode": "TR"},
        {"curracccode": "CARI002", "curraccdescription": "Çankaya Lojistik Ltd.", "langcode": "TR"},
        {"curracccode": "CARI003", "curraccdescription": "Yenimahalle Gıda A.Ş.", "langcode": "TR"},
        {"curracccode": "CARI004", "curraccdescription": "Marmara Teknoloji", "langcode": "TR"},
        {"curracccode": "CARI005", "curraccdescription": "Ege Danışmanlık", "langcode": "TR"}
    ])

    # 4. cditem
    dinamik_guvenli_ekle(cursor, "cditem", [
        {"itemcode": "ITM001", "itemtypecode": 1, "companycode": 1},
        {"itemcode": "ITM002", "itemtypecode": 1, "companycode": 1},
        {"itemcode": "ITM003", "itemtypecode": 1, "companycode": 1},
        {"itemcode": "ITM004", "itemtypecode": 1, "companycode": 1},
        {"itemcode": "ITM005", "itemtypecode": 1, "companycode": 1}
    ])

    # 5. cditemdesc
    dinamik_guvenli_ekle(cursor, "cditemdesc", [
        {"itemcode": "ITM001", "itemdescription": "Kârlılık Analiz Yazılımı", "langcode": "TR"},
        {"itemcode": "ITM002", "itemdescription": "Organik Sızma Zeytinyağı", "langcode": "TR"},
        {"itemcode": "ITM003", "itemdescription": "Sürdürülebilirlik Raporlama Aracı", "langcode": "TR"},
        {"itemcode": "ITM004", "itemdescription": "Oversize T-Shirt", "langcode": "TR"},
        {"itemcode": "ITM005", "itemdescription": "ERP Mimarisi Eğitim Seti", "langcode": "TR"}
    ])

    # 6. trstock (Net Getiri ve Maliyet Hesapları İçin Hareketler)
    dinamik_guvenli_ekle(cursor, "trstock", [
        {"curracccode": "CARI001", "itemcode": "ITM001", "createddate": "2026-07-08"}, # Son 15 Gün
        {"curracccode": "CARI001", "itemcode": "ITM001", "createddate": "2026-06-08"}, # Son 45 Gün
        {"curracccode": "CARI001", "itemcode": "ITM003", "createddate": "2026-05-08"}, # Son 75 Gün
        {"curracccode": "CARI002", "itemcode": "ITM002", "createddate": "2026-07-13"},
        {"curracccode": "CARI003", "itemcode": "ITM004", "createddate": "2026-05-23"}
    ])

    conn.commit()
    cursor.close()
    conn.close()

    print("🚀 TEBRİKLER! Veriler dinamik olarak sıfır hatayla yüklendi.")
    print(" 📌 Tablolar hazır: cdoffice, cdcurracc, cdcurraccdesc, cditem, cditemdesc, trstock")

if __name__ == "__main__":
    hatasiz_sandbox_kur()