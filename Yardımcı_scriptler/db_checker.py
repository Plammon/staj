import psycopg2
from psycopg2.extras import RealDictCursor

# 1. Yeni Veritabanı ve Kullanıcı Bilgilerimiz
DB_CONFIG = {
    "dbname": "staj_yeni",
    "user": "baran",
    "password": "4658",
    "host": "127.0.0.1",
    "port": "5432"
}

def veritabani_baglantisi_al():
    """PostgreSQL veritabanı bağlantısı oluşturur."""
    try:
        return psycopg2.connect(**DB_CONFIG)
    except Exception as e:
        print(f"❌ Veritabanına bağlanılamadı: {e}")
        return None

def tum_tablolari_listele(cursor):
    """Veritabanındaki public şemasında bulunan tüm tabloları getirir."""
    cursor.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public' AND table_type = 'BASE TABLE'
        ORDER BY table_name;
    """)
    return [row['table_name'] for row in cursor.fetchall()]

def tablo_verisini_getir(cursor, tablo_adi, limit=100):
    """
    Belirtilen tablonun içeriğini ve toplam kayıt sayısını dict/json formatında geri döndürür.
    Proje içinde veri çekip işlemek istediğinde bu fonksiyonu çağırabilirsin.
    """
    cursor.execute(f'SELECT COUNT(*) as toplam FROM "{tablo_adi}";')
    toplam = cursor.fetchone()['toplam']

    cursor.execute(f'SELECT * FROM "{tablo_adi}" LIMIT %s;', (limit,))
    kayitlar = cursor.fetchall()  # RealDictCursor sayesinde listenin içi dict doludur

    return {
        "tablo_adi": tablo_adi,
        "toplam_kayit": toplam,
        "veri": kayitlar
    }

def tablo_icerigini_yazdir(cursor, tablo_adi, limit=10):
    """Belirtilen tablonun içeriğini ve toplam kayıt sayısını konsola basar."""
    sonuc = tablo_verisini_getir(cursor, tablo_adi, limit)
    toplam = sonuc["toplam_kayit"]
    kayitlar = sonuc["veri"]

    print(f"\n📌 TABLO: [{tablo_adi.upper()}] (Toplam Kayıt: {toplam})")
    print("=" * 70)

    if not kayitlar:
        print("⚠️  Bu tabloda henüz hiç veri/kayıt yok.")
        print("-" * 70)
        return

    # Sütun Başlıkları
    sutunlar = list(kayitlar[0].keys())
    print(" | ".join([f"{sutun:^16}" for sutun in sutunlar]))
    print("-" * 70)

    # Satırlar
    for satir in kayitlar:
        satir_str = []
        for sutun in sutunlar:
            val = str(satir[sutun]) if satir[sutun] is not None else "NULL"
            if len(val) > 14:
                val = val[:11] + "..."
            satir_str.append(f"{val:^16}")
        print(" | ".join(satir_str))
    print("-" * 70)

def main():
    connection = veritabani_baglantisi_al()
    if not connection:
        return

    cursor = connection.cursor(cursor_factory=RealDictCursor)
    tablolar = tum_tablolari_listele(cursor)

    if not tablolar:
        print("⚠️ Veritabanında hiç tablo bulunamadı.")
        connection.close()
        return

    print("\n🔍 --- POSTGRESQL VERİTABANI İÇERİK İNCELEYİCİ (staj_yeni) ---")
    print(f"Mevcut Tablolar ({len(tablolar)} Adet): {', '.join(tablolar)}\n")
    print("1. Tüm Tabloların İçeriğini Dök (Özet)")
    print("2. Sadece Belirli Bir Tabloyu Dök")
    print("3. Programatik Kullanım Örneği (Veriyi Dict Olarak Dön)")
    print("0. Çıkış")
    
    secim = input("\nSeciminiz (0/1/2/3): ").strip()

    if secim == "1":
        for t in tablolar:
            tablo_icerigini_yazdir(cursor, t, limit=5)
    elif secim == "2":
        hedef_tablo = input(f"\nTablo adı yazın ({'/'.join(tablolar[:5])}...): ").strip()
        if hedef_tablo in tablolar:
            tablo_icerigini_yazdir(cursor, hedef_tablo, limit=20)
        else:
            print(f"❌ '{hedef_tablo}' adında bir tablo bulunamadı.")
    elif secim == "3":
        hedef_tablo = input("\nVerisi döndürülecek tablo adı: ").strip()
        if hedef_tablo in tablolar:
            veri_paketi = tablo_verisini_getir(cursor, hedef_tablo, limit=5)
            print("\n🔄 Geri Döndürülen Veri Yapısı (Python Dictionary):")
            print(veri_paketi)
        else:
            print(f"❌ '{hedef_tablo}' adında bir tablo bulunamadı.")
    else:
        print("Çıkış yapıldı.")

    cursor.close()
    connection.close()

if __name__ == "__main__":
    main()