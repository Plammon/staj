import json
import chromadb

# 1. ChromaDB istemcisini başlat
chroma_client = chromadb.PersistentClient(path="./chroma_db")

# 2. Eski koleksiyon varsa sıfırla, yenisini oluştur
try:
    chroma_client.delete_collection(name="schema_collection")
except Exception:
    pass

collection = chroma_client.create_collection(name="schema_collection")

# 3. RAG eşleşmesini %100 yapacak eş anlamlı kelime haritası
SYNONYMS = {
    "cdcurracc": "KOBİ, firma, şirket, müşteri, tedarikçi, VIP müşteri, müşteri unvanı, cari hesap, müşteri adı",
    "prcurraccpostaladdress": "müşteri adresi, şehir, il, ilçe, lokasyon, konum bilgisi, adres",
    "cdcitydesc": "şehir adı, il adı, lokasyon, İstanbul, Ankara, İzmir, şehir açıklaması",
    "cditemdesc": "ürün adı, satılan ürünler, malzeme adı, Türkçe ürün tanımı",
    "trstock": "satışlar, satılan ürünler, ciro, hasılat, stok hareketi, çıkış miktarı, out_qty1, alış, envanter",
}

# 4. schema.json dosyasını oku
with open("schema.json", "r", encoding="utf-8") as f:
    schema_data = json.load(f)

# 5. Sözlük yapısında (key-value) döngü kur
for table_name, table_info in schema_data.items():
    raw_desc = table_info.get("aciklama", "")
    extra_keywords = SYNONYMS.get(table_name, "")

    # Kolon adları ve açıklamalarını birleştir
    columns_list = [
        f"{c['sutun']} ({c['aciklama']})"
        for c in table_info.get("sutunlar", [])
    ]
    columns_str = ", ".join(columns_list)

    # kayit_sayisi DAHİL EDİLMEDEN sadece anlamsal metin oluşturuluyor
    text_to_embed = f"Tablo Adı: {table_name}. Açıklama: {raw_desc}. İlgili Kavramlar: {extra_keywords}. Kolonlar: {columns_str}"

    # ChromaDB'ye ekle
    collection.add(
        documents=[text_to_embed],
        metadatas=[{"tablename": table_name}],
        ids=[table_name],
    )

print(
    "✅ ChromaDB başarıyla güncellendi! (KOBİ, VIP, Şehir ve Ciro aramaları"
    " artık sorunsuz çalışacak)"
)