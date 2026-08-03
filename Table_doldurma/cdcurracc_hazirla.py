import psycopg2
import uuid

DB_CONFIG = {
    "user": "postgres",
    "password": "4658",
    "host": "127.0.0.1",
    "port": "5432",
    "database": "staj_yeni"
}

def parent_tabloya_kayit_garantile(cursor, parent_table, parent_col, istenen_deger):
    """
    Parent tabloda istenen_deger anahtarının var olduğunu garanti eder.
    Yoksa parent tablonun zorunlu sütunlarını doldurarak otomatik ekler.
    """
    try:
        cursor.execute(f"SELECT 1 FROM {parent_table} WHERE {parent_col} = %s LIMIT 1;", (istenen_deger,))
        if cursor.fetchone():
            return istenen_deger
    except Exception:
        pass

    # Kayıt yoksa parent tablonun sütunlarını çek ve güvenli kayıt at
    cursor.execute(f"""
        SELECT column_name, data_type, is_nullable, column_default
        FROM information_schema.columns 
        WHERE table_name = '{parent_table}' AND is_generated = 'NEVER'
        ORDER BY ordinal_position;
    """)
    p_cols = cursor.fetchall()
    
    satir = {}
    for col_name, data_type, is_nullable, col_default in p_cols:
        col_lower = col_name.lower()
        dt_lower = data_type.lower()
        
        if col_lower == parent_col.lower():
            satir[col_name] = istenen_deger
        elif "uuid" in dt_lower:
            satir[col_name] = str(uuid.uuid4())
        elif any(t in dt_lower for t in ['int', 'numeric', 'double', 'real', 'smallint']):
            satir[col_name] = 1
        elif 'bool' in dt_lower:
            satir[col_name] = False
        elif any(t in dt_lower for t in ['date', 'time', 'timestamp']):
            satir[col_name] = '2026-07-23'
        else:
            satir[col_name] = 'OF001' if 'office' in col_lower else 'TR'

    cols = list(satir.keys())
    vals = [satir[k] for k in cols]
    placeholders = ", ".join(["%s"] * len(cols))
    cols_str = ", ".join(cols)

    query = f"INSERT INTO {parent_table} ({cols_str}) VALUES ({placeholders}) ON CONFLICT DO NOTHING;"
    try:
        cursor.execute(query, vals)
    except Exception:
        pass
    
    return istenen_deger

def cdcurracc_tam_doldur():
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    tablo_adi = "cdcurracc"

    print(f"🧹 '{tablo_adi}' ve Foreign Key bağımlılıkları taranıyor...")

    # 1. cdcurracc üzerindeki TÜM Foreign Key kısıtlamalarını sorgula
    cursor.execute(f"""
        SELECT
            kcu.column_name AS child_column,
            ccu.table_name AS parent_table,
            ccu.column_name AS parent_column
        FROM information_schema.table_constraints tc
        JOIN information_schema.key_column_usage kcu ON tc.constraint_name = kcu.constraint_name
        JOIN information_schema.constraint_column_usage ccu ON tc.constraint_name = ccu.constraint_name
        WHERE tc.constraint_type = 'FOREIGN KEY' AND tc.table_name = '{tablo_adi}';
    """)
    fk_baglantilari = cursor.fetchall()
    
    fk_map = {}
    for child_col, parent_tbl, parent_col in fk_baglantilari:
        fk_map[child_col] = (parent_tbl, parent_col)

    # 2. cdcurracc tablosunu temizle
    cursor.execute(f"TRUNCATE TABLE {tablo_adi} CASCADE;")

    # 3. Sadece elle değer girilebilir sütunları çek
    cursor.execute(f"""
        SELECT column_name, data_type, is_nullable, column_default
        FROM information_schema.columns 
        WHERE table_name = '{tablo_adi}'
          AND is_generated = 'NEVER'
        ORDER BY ordinal_position;
    """)
    sutun_bilgileri = cursor.fetchall()

    print(f"🌱 '{tablo_adi}' tablosuna 10 adet tam uyumlu KOBİ kaydı ekleniyor...")

    for i in range(1, 11):
        cari_kodu = f"CARI{i:03d}"
        satir = {}

        for col_name, data_type, is_nullable, col_default in sutun_bilgileri:
            col_lower = col_name.lower()
            dt_lower = data_type.lower()

            # A) Bu sütun bir Foreign Key ise, önce parent tabloyu besle
            if col_name in fk_map:
                p_table, p_col = fk_map[col_name]
                
                if any(t in dt_lower for t in ['int', 'numeric', 'double', 'real', 'smallint']):
                    val = 1
                elif "office" in col_lower:
                    val = "OF001"
                else:
                    val = "TR"

                parent_tabloya_kayit_garantile(cursor, p_table, p_col, val)
                satir[col_name] = val

            # B) Sütuna Özel Değerler
            elif col_lower == "curracccode":
                satir[col_name] = cari_kodu
            elif col_lower == "curracctypecode":
                satir[col_name] = 1
            elif "company" in col_lower:
                satir[col_name] = 1
            elif "office" in col_lower:
                val = "OF001"
                parent_tabloya_kayit_garantile(cursor, "cdoffice", "officecode", val)
                satir[col_name] = val
            elif "fullname" in col_lower:
                satir[col_name] = f"KOBİ Firma {i} A.Ş."
            elif "firstname" in col_lower:
                satir[col_name] = f"KOBİ_{i}"
            elif "lastname" in col_lower:
                satir[col_name] = "Ticaret"

            # C) Veri Tipi Eşlemeleri
            elif "uuid" in dt_lower:
                satir[col_name] = str(uuid.uuid4())
            elif any(t in dt_lower for t in ['int', 'numeric', 'double', 'real', 'smallint']):
                satir[col_name] = 1
            elif 'bool' in dt_lower:
                satir[col_name] = False
            elif any(t in dt_lower for t in ['date', 'time', 'timestamp']):
                satir[col_name] = '2026-07-23'
            else:
                satir[col_name] = 'TR'

        cols = list(satir.keys())
        vals = [satir[k] for k in cols]
        placeholders = ", ".join(["%s"] * len(cols))
        cols_str = ", ".join(cols)

        query = f"INSERT INTO {tablo_adi} ({cols_str}) VALUES ({placeholders});"
        cursor.execute(query, vals)

    conn.commit()
    cursor.close()
    conn.close()

    print(f"\n🚀 TEBRİKLER! '{tablo_adi}' tablosuna 10 adet KOBİ / Cari kaydı SIFIR HATAYLA yüklendi.")

if __name__ == "__main__":
    cdcurracc_tam_doldur()