import psycopg2
from faker import Faker
import random
from datetime import datetime, timedelta

# Türkçe mock veri üreticisi
fake = Faker('tr_TR')

# Veritabanı Bağlantı Bilgileri
DB_PARAMS = {
    "dbname": "staj_yeni",
    "user": "baran",
    "password": "4658",
    "host": "127.0.0.1",
    "port": "5432"
}

def populate_database():
    conn = None
    cursor = None
    try:
        conn = psycopg2.connect(**DB_PARAMS)
        cursor = conn.cursor()
        print("Veritabanına başarıyla bağlanıldı!")

        # 0. cdState (Eyalet/Bölge)
        cursor.execute("""
            INSERT INTO cdState (StateCode, CountryCode, IsBlocked)
            VALUES (%s, %s, %s)
            ON CONFLICT (StateCode) DO NOTHING;
        """, ('TR', 'TR', False))
        print("-> cdState tablosuna 'TR' kaydı eklendi.")

        # 1. cdCity (Şehirler)
        cities = ["35", "34", "06", "16", "07"]
        for code in cities:
            cursor.execute("""
                INSERT INTO cdCity (CityCode, StateCode, IsBlocked)
                VALUES (%s, %s, %s)
                ON CONFLICT (CityCode) DO NOTHING;
            """, (code, 'TR', False))
        print("-> cdCity tablosuna veriler eklendi.")

        # 1.5. cdOffice (Ofisler)
        cursor.execute("""
            INSERT INTO cdOffice (OfficeCode, CompanyCode, IsExecutiveOffice, IsBlocked)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (OfficeCode) DO NOTHING;
        """, ('MERKEZ', 1, True, False))
        print("-> cdOffice tablosuna 'MERKEZ' kaydı eklendi.")

        # 2. cdCurrAcc (Cari Hesaplar / Müşteriler - Tedarikçiler)
        curr_accounts = []  # (CurrAccTypeCode, CurrAccCode) çiftlerini tutacağız
        for i in range(1, 21):
            curr_code = f"CURR_{i:03d}"
            type_code = random.choice([1, 3])  # 1: Müşteri, 3: Tedarikçi
            curr_accounts.append((type_code, curr_code))
            
            first_name = fake.first_name()
            last_name = fake.last_name()
            
            cursor.execute("""
                INSERT INTO cdCurrAcc (
                    CurrAccTypeCode, CurrAccCode, CompanyCode, OfficeCode,
                    FirstName, LastName, IsIndividualAcc, IdentityNum, TaxNumber,
                    CreditLimit, CurrencyCode
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (CurrAccTypeCode, CurrAccCode) DO NOTHING;
            """, (
                type_code,
                curr_code,
                1,                               # CompanyCode
                'MERKEZ',                        # OfficeCode
                first_name,
                last_name,
                True,
                fake.ssn(),                      # TC No
                fake.numerify('##########'),     # 10 haneli Vergi No
                random.randint(10000, 500000),   # Kredi Limiti
                'TRY'
            ))
        print("-> cdCurrAcc tablosuna 20 adet cari kayıt eklendi.")

        # 2.5. cdWarehouse (Depolar)
        sample_curr_type, sample_curr_code = curr_accounts[0]
        cursor.execute("""
            INSERT INTO cdWarehouse (WarehouseCode, OfficeCode, CurrAccTypeCode, CurrAccCode, IsBlocked)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (WarehouseCode) DO NOTHING;
        """, ('WH001', 'MERKEZ', sample_curr_type, sample_curr_code, False))
        print("-> cdWarehouse tablosuna 'WH001' kaydı eklendi.")

        # 3. cdItem (Ürünler / Stok Kartları)
        item_codes = []
        for i in range(1, 15):
            item_code = f"PRD_{i:03d}"
            item_codes.append(item_code)
            
            cursor.execute("""
                INSERT INTO cdItem (
                    ItemTypeCode, ItemCode, UnitOfMeasureCode1, CompanyCode
                ) VALUES (%s, %s, %s, %s)
                ON CONFLICT (ItemTypeCode, ItemCode) DO NOTHING;
            """, (1, item_code, 'AD', 1))
        print("-> cdItem tablosuna 14 adet ürün eklendi.")

        # 4. prItemVariant (Ürün Varyantları)
        variants = []
        colors = ["KRMZ", "SYH", "MVI", "BYZ"]
        for item_code in item_codes:
            for color in random.sample(colors, 2):  # Her ürüne 2 renk varyantı
                variants.append((item_code, color))
                cursor.execute("""
                    INSERT INTO prItemVariant (
                        ItemTypeCode, ItemCode, ColorCode, ItemDim1Code, ItemDim2Code, ItemDim3Code
                    ) VALUES (%s, %s, %s, %s, %s, %s)
                    ON CONFLICT (ItemTypeCode, ItemCode, ColorCode, ItemDim1Code, ItemDim2Code, ItemDim3Code) DO NOTHING;
                """, (1, item_code, color, 'STD', 'STD', 'STD'))
        print("-> prItemVariant tablosuna varyantlar eklendi.")

        # 5. trStock (Stok Hareketleri)
        for _ in range(50):
            item_code, color = random.choice(variants)
            curr_type, curr_code = random.choice(curr_accounts)
            from_curr_type, from_curr_code = random.choice(curr_accounts)
            is_return = random.choice([True, False])
            in_qty = random.choice([0, random.randint(1, 100)])
            out_qty = 0 if in_qty > 0 else random.randint(1, 50)
            
            random_date = fake.date_between(start_date='-60d', end_date='today')

            cursor.execute("""
                INSERT INTO trStock (
                    TransTypeCode, ProcessCode, InnerProcessCode, IsReturn,
                    DocumentDate, DocumentNumber, OperationDate, ItemTypeCode, ItemCode,
                    ColorCode, ItemDim1Code, ItemDim2Code, ItemDim3Code,
                    CurrAccTypeCode, CurrAccCode, 
                    StoreTypeCode, StoreCode,
                    FromStoreTypeCode, FromStoreCode,
                    FromOfficeCode, FromWarehouseCode,
                    CompanyCode, OfficeCode, WarehouseCode,
                    In_Qty1, In_Qty2, Out_Qty1, Out_Qty2,
                    LocalCurrencyCode, DocCurrencyCode
                ) VALUES (
                    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
                );
            """, (
                1, 'PURCHASE', 'INVOICE', is_return,
                random_date, f"DOC{random.randint(10000, 99999)}", random_date, 1, item_code,
                color, 'STD', 'STD', 'STD',
                curr_type, curr_code,
                curr_type, curr_code,          # StoreTypeCode & StoreCode artık gerçek tiplere bağlı
                from_curr_type, from_curr_code,
                'MERKEZ', 'WH001',
                1, 'MERKEZ', 'WH001',
                float(in_qty), float(in_qty), float(out_qty), float(out_qty),
                'TRY', 'TRY'
            ))
        print("-> trStock tablosuna 50 adet stok hareketi basıldı.")

        # Değişiklikleri veritabanına kaydet
        conn.commit()
        print("\n🚀 İşlem başarıyla tamamlandı! Tüm veriler kaydedildi.")

    except Exception as error:
        print("\n❌ Hata oluştu:", error)
        if conn:
            conn.rollback()
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

if __name__ == "__main__":
    populate_database()