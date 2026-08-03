import psycopg2
import uuid
from datetime import datetime, timedelta
import random

DB_CONFIG = {
    "dbname": "staj_yeni",
    "user": "postgres",
    "password": "4658",  # Kendi veritabanı şifreniz
    "host": "localhost",
    "port": "5432"
}

EMPTY_TABLES = [
    "cdcitydesc", "cdcolordesc", "cdcostofgoodssoldperiod", "cdcountrydesc",
    "cdcurraccattributedesc", "cddistrict", "cddistrictdesc", "cditemattributedesc",
    "cdofficedesc", "cdpaymentplandesc", "cdpricegroup", "cdpricegroupdesc",
    "cdstatedesc", "cdwarehousedesc", "dfmonthlyturnovertarget",
    "dfstoretotaldiscountauthority", "pramountrulebracket", "prcurracccommunication",
    "prcurraccpersonalinfo", "prcurraccpostaladdress", "pritembarcode", "pritembaseprice"
]

def fill_remaining():
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        conn.autocommit = True
        cursor = conn.cursor()
        cursor.execute("SET session_replication_role = 'replica';")
        print("🔌 Bağlantı kuruldu. Kalan 22 boş tablo dinamik olarak dolduruluyor...\n")

        for table_name in EMPTY_TABLES:
            # Sütun bilgilerini çekiyoruz
            cursor.execute(f"""
                SELECT column_name, data_type
                FROM information_schema.columns
                WHERE table_name = '{table_name}';
            """)
            cols_info = cursor.fetchall()
            if not cols_info:
                print(f"⚠️ '{table_name}' tablosunun sütun bilgisi alınamadı, atlandı.")
                continue

            success_count = 0
            for i in range(1, 11):
                row_data = {}
                for col_name, data_type in cols_info:
                    col_lower = col_name.lower()
                    dt_lower = data_type.lower()

                    if "uuid" in dt_lower:
                        row_data[col_name] = str(uuid.uuid4())
                    elif "bool" in dt_lower:
                        row_data[col_name] = False
                    elif any(t in dt_lower for t in ["double", "float", "real", "numeric", "decimal"]):
                        row_data[col_name] = 10.0
                    elif any(t in dt_lower for t in ["int", "smallint", "bigint", "serial"]):
                        row_data[col_name] = i
                    elif any(t in dt_lower for t in ["date", "time"]):
                        row_data[col_name] = datetime.now() - timedelta(days=i)
                    else:  # varchar, text, char
                        if "lang" in col_lower:
                            row_data[col_name] = "TR"
                        elif "code" in col_lower:
                            row_data[col_name] = f"COD_{100 + i}"
                        elif "desc" in col_lower or "description" in col_lower or "name" in col_lower:
                            row_data[col_name] = f"Test Açıklama {i}"
                        elif "company" in col_lower:
                            row_data[col_name] = "1"
                        elif "office" in col_lower:
                            row_data[col_name] = "OFF_101"
                        elif "warehouse" in col_lower:
                            row_data[col_name] = "WH_101"
                        elif "curracc" in col_lower:
                            row_data[col_name] = f"CURR_{100 + i}"
                        elif "item" in col_lower:
                            row_data[col_name] = f"PRD_{100 + i}"
                        elif "barcode" in col_lower:
                            row_data[col_name] = f"86900000000{i}"
                        else:
                            row_data[col_name] = f"DEF_{i}"

                cols = list(row_data.keys())
                vals = list(row_data.values())

                cols_str = '", "'.join(cols)
                placeholders = ', '.join(['%s'] * len(vals))
                insert_sql = f'INSERT INTO "{table_name}" ("{cols_str}") VALUES ({placeholders}) ON CONFLICT DO NOTHING;'

                try:
                    cursor.execute(insert_sql, vals)
                    success_count += 1
                except Exception:
                    pass  # Hata alan tekil satır olursa atla

            print(f"✅ '{table_name}' tablosuna {success_count} satır eklendi.")

        cursor.execute("SET session_replication_role = 'origin';")
        cursor.close()
        conn.close()
        print("\n🎉 İŞLEM TAMAMLANDI! Tüm boş tablolar dolduruldu.")

    except Exception as e:
        print(f"❌ HATA: {str(e)}")

if __name__ == "__main__":
    fill_remaining()