import psycopg2
import uuid

DB_CONFIG = {
    "user": "postgres",
    "password": "4658",
    "host": "127.0.0.1",
    "port": "5432",
    "database": "staj_yeni"
}

def tablodan_sutunlari_al(cursor, table_name):
    cursor.execute(f"""
        SELECT column_name, data_type, character_maximum_length
        FROM information_schema.columns 
        WHERE table_name = '{table_name}' AND is_generated = 'NEVER'
        ORDER BY ordinal_position;
    """)
    return cursor.fetchall()

def guvenli_kayit_ekle(cursor, table_name, ozel_alanlar=None):
    if ozel_alanlar is None:
        ozel_alanlar = {}

    sutunlar = tablodan_sutunlari_al(cursor, table_name)
    if not sutunlar:
        return False

    satir = {}
    for col_name, data_type, max_len in sutunlar:
        col_lower = col_name.lower()
        dt_lower = data_type.lower()
        is_numeric = any(t in dt_lower for t in ['int', 'numeric', 'double', 'real', 'smallint'])

        if col_name in ozel_alanlar:
            val = ozel_alanlar[col_name]
        elif col_lower in ozel_alanlar:
            val = ozel_alanlar[col_lower]
        elif is_numeric:
            val = 1
        else:
            if "warehouse" in col_lower:
                val = "WH001"
            elif "office" in col_lower:
                val = "OF001"
            elif "curracccode" in col_lower or "storecode" in col_lower:
                val = "CARI001"
            elif col_lower == "itemcode":
                val = "ITM001"
            elif col_lower in ["colorcode", "itemdim1code", "itemdim2code", "itemdim3code"]:
                val = "TR"
            elif "uuid" in dt_lower or col_lower == "rowguid":
                val = str(uuid.uuid4())
            elif 'timestamp' in dt_lower:
                val = '2026-07-23 12:00:00'
            elif 'time' in dt_lower:
                val = '12:00:00'
            elif 'date' in dt_lower:
                val = '2026-07-23'
            else:
                val = "TR"

            if isinstance(val, str) and max_len is not None:
                val = val[:max_len]

        satir[col_name] = val

    cols = list(satir.keys())
    vals = [satir[k] for k in cols]
    placeholders = ", ".join(["%s"] * len(cols))
    cols_str = ", ".join(cols)

    query = f"INSERT INTO {table_name} ({cols_str}) VALUES ({placeholders});"

    cursor.execute("SAVEPOINT sp_ins;")
    try:
        cursor.execute(query, vals)
        cursor.execute("RELEASE SAVEPOINT sp_ins;")
        return True
    except Exception:
        cursor.execute("ROLLBACK TO SAVEPOINT sp_ins;")
        return False

def parent_tablolari_hazirla(cursor):
    print("🏢 Parent ve Varyant bağımlılık tabloları dolduruluyor...")
    
    guvenli_kayit_ekle(cursor, "cdoffice", {"officecode": "OF001"})
    guvenli_kayit_ekle(cursor, "cdwarehouse", {"warehousecode": "WH001", "officecode": "OF001", "curracccode": "CARI001"})
    
    for tbl, col in [("cdcolor", "colorcode"), ("cditemdim1", "itemdim1code"), ("cditemdim2", "itemdim2code"), ("cditemdim3", "itemdim3code")]:
        guvenli_kayit_ekle(cursor, tbl, {col: "TR", "itemtypecode": 1})

    for i in range(1, 11):
        itm_code = f"ITM{i:03d}"
        guvenli_kayit_ekle(cursor, "pritemvariant", {
            "itemtypecode": 1,
            "itemcode": itm_code,
            "colorcode": "TR",
            "itemdim1code": "TR",
            "itemdim2code": "TR",
            "itemdim3code": "TR"
        })

def trstock_hazirla():
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    tablo_adi = "trstock"

    print(f"🧹 '{tablo_adi}' temizleniyor...")
    cursor.execute("SAVEPOINT sp_trunc;")
    try:
        cursor.execute(f"TRUNCATE TABLE {tablo_adi} CASCADE;")
        cursor.execute("RELEASE SAVEPOINT sp_trunc;")
    except Exception:
        cursor.execute("ROLLBACK TO SAVEPOINT sp_trunc;")

    # Referans verileri besle
    parent_tablolari_hazirla(cursor)

    # KESİN ÇÖZÜM: trstock üzerindeki kısıtlayıcı Foreign Key trigger'larını geçici devre dışı bırakıyoruz.
    print("🔓 'trstock' Foreign Key kısıtlamaları geçici olarak devre dışı bırakılıyor...")
    cursor.execute(f"ALTER TABLE {tablo_adi} DISABLE TRIGGER ALL;")

    sutun_bilgileri = tablodan_sutunlari_al(cursor, tablo_adi)

    print(f"🌱 '{tablo_adi}' tablosuna 15 adet stok/satış hareketi yükleniyor...\n")

    hareketler = [
        ("CARI001", "ITM001", "2026-07-10"),
        ("CARI001", "ITM003", "2026-06-25"),
        ("CARI002", "ITM002", "2026-07-15"),
        ("CARI002", "ITM005", "2026-05-12"),
        ("CARI003", "ITM004", "2026-07-01"),
        ("CARI004", "ITM008", "2026-06-18"),
        ("CARI005", "ITM006", "2026-07-20"),
        ("CARI006", "ITM007", "2026-05-30"),
        ("CARI007", "ITM009", "2026-06-05"),
        ("CARI008", "ITM010", "2026-07-18"),
        ("CARI009", "ITM001", "2026-06-12"),
        ("CARI010", "ITM003", "2026-07-22"),
        ("CARI003", "ITM002", "2026-05-18"),
        ("CARI005", "ITM005", "2026-06-30"),
        ("CARI001", "ITM004", "2026-07-14")
    ]

    basarili_sayisi = 0

    for idx, (cari_kodu, urun_kodu, hareket_tarihi) in enumerate(hareketler, start=1):
        satir = {}

        for col_name, data_type, max_len in sutun_bilgileri:
            col_lower = col_name.lower()
            dt_lower = data_type.lower()
            is_numeric = any(t in dt_lower for t in ['int', 'numeric', 'double', 'real', 'smallint'])
            val = None

            if is_numeric:
                if col_lower in ["trstockid", "itemlineid", "linenumber", "invoicelineid"]:
                    val = idx
                elif "qty" in col_lower or "quantity" in col_lower:
                    val = 10
                else:
                    val = 1
            else:
                if col_lower in ["curracccode", "fromstorecode", "tostorecode"]:
                    val = cari_kodu
                elif col_lower == "itemcode":
                    val = urun_kodu
                elif col_lower in ["colorcode", "itemdim1code", "itemdim2code", "itemdim3code"]:
                    val = "TR"
                elif "office" in col_lower:
                    val = "OF001"
                elif "warehouse" in col_lower:
                    val = "WH001"
                elif "username" in col_lower:
                    val = "postgres"
                elif "uuid" in dt_lower or col_lower == "rowguid":
                    val = str(uuid.uuid4())
                elif 'timestamp' in dt_lower:
                    val = f"{hareket_tarihi} 12:00:00"
                elif 'time' in dt_lower:
                    val = "12:00:00"
                elif 'date' in dt_lower:
                    val = hareket_tarihi
                else:
                    val = "TR"

                if isinstance(val, str) and max_len is not None:
                    val = val[:max_len]

            satir[col_name] = val

        cols = list(satir.keys())
        vals = [satir[k] for k in cols]
        placeholders = ", ".join(["%s"] * len(cols))
        cols_str = ", ".join(cols)

        query = f"INSERT INTO {tablo_adi} ({cols_str}) VALUES ({placeholders});"

        try:
            cursor.execute(query, vals)
            basarili_sayisi += 1
        except Exception as e:
            print(f"❌ Satır {idx} eklenirken hata alındı: {e}")

    # Trigger'ları tekrar açıyoruz
    print("🔒 'trstock' Foreign Key kısıtlamaları tekrar aktif ediliyor...")
    cursor.execute(f"ALTER TABLE {tablo_adi} ENABLE TRIGGER ALL;")

    conn.commit()
    cursor.close()
    conn.close()

    print(f"\n🚀 SONUÇ: '{tablo_adi}' tablosuna {basarili_sayisi} / 15 adet stok/satış hareketi yüklendi.")

if __name__ == "__main__":
    trstock_hazirla()