import psycopg2

DB_CONFIG = {
    "user": "postgres",
    "password": "4658",
    "host": "127.0.0.1",
    "port": "5432",
    "database": "staj_yeni"
}

def generate_data_dictionary_prompt() -> str:
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    # 1. Tüm Tabloları, Sütunları, Veri Tiplerini ve PK Bilgilerini Çek
    cursor.execute("""
        SELECT 
            c.table_name,
            c.column_name,
            c.data_type,
            c.character_maximum_length,
            CASE WHEN pk.column_name IS NOT NULL THEN TRUE ELSE FALSE END as is_pk
        FROM information_schema.columns c
        LEFT JOIN (
            SELECT kcu.table_name, kcu.column_name
            FROM information_schema.table_constraints tc
            JOIN information_schema.key_column_usage kcu 
              ON tc.constraint_name = kcu.constraint_name 
             AND tc.table_schema = kcu.table_schema
            WHERE tc.constraint_type = 'PRIMARY KEY'
        ) pk ON c.table_name = pk.table_name AND c.column_name = pk.column_name
        WHERE c.table_schema = 'public'
        ORDER BY c.table_name, c.ordinal_position;
    """)
    columns_data = cursor.fetchall()

    # 2. Tüm Foreign Key (FK) İlişkilerini Çek
    cursor.execute("""
        SELECT
            tc.table_name AS child_table,
            kcu.column_name AS child_column,
            ccu.table_name AS parent_table,
            ccu.column_name AS parent_column
        FROM information_schema.table_constraints tc
        JOIN information_schema.key_column_usage kcu 
          ON tc.constraint_name = kcu.constraint_name 
         AND tc.table_schema = kcu.table_schema
        JOIN information_schema.constraint_column_usage ccu 
          ON tc.constraint_name = ccu.constraint_name 
         AND tc.table_schema = ccu.table_schema
        WHERE tc.constraint_type = 'FOREIGN KEY' AND tc.table_schema = 'public';
    """)
    fk_data = cursor.fetchall()

    cursor.close()
    conn.close()

    # Verileri Tablo Bazlı Grupla
    tables = {}
    for table_name, col_name, data_type, max_len, is_pk in columns_data:
        if table_name not in tables:
            tables[table_name] = []
        
        type_str = f"{data_type}({max_len})" if max_len else data_type
        pk_str = ", PK" if is_pk else ""
        tables[table_name].append(f"   - {col_name} ({type_str}{pk_str})")

    # Prompt Metnini İnşa Et
    prompt = "VERİ SÖZLÜĞÜ (DATA DICTIONARY) VE VERİ TİPLERİ:\n\n"
    
    for table_name, col_list in tables.items():
        prompt += f"### Tablo: {table_name}\n"
        prompt += "\n".join(col_list) + "\n\n"

    if fk_data:
        prompt += "TABLOLAR ARASI İLİŞKİLER (FOREIGN KEYS):\n"
        for child_tbl, child_col, parent_tbl, parent_col in fk_data:
            prompt += f"- `{child_tbl}.{child_col}` -> `{parent_tbl}.{parent_col}`\n"

    return prompt

if __name__ == "__main__":
    schema_prompt = generate_data_dictionary_prompt()
    print("📋 VERİTABANINDAN OTOMATİK ÜRETİLEN PROMPT METNİ:\n")
    print("=" * 60)
    print(schema_prompt)
    print("=" * 60)