import json
import chromadb
from chromadb.utils import embedding_functions

# Türkçe destekli embedding modeli
embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="paraphrase-multilingual-MiniLM-L12-v2"
)

# 34 Tablonun Nebim V3 İlişki Haritası
NEBIM_GRAPH = {
    "trstock": ["cditem", "cdcurracc", "cdwarehouse", "cdoffice", "pritemvariant"],
    "cditem": ["cditemdesc", "pritemvariant", "pritembarcode", "pritembaseprice", "cditemattributedesc"],
    "cditemdesc": ["cditem"],
    "pritemvariant": ["cditem", "cdcolordesc"],
    "cdcolordesc": ["pritemvariant"],
    "pritembarcode": ["cditem", "pritemvariant"],
    "pritembaseprice": ["cditem"],
    "cditemattributedesc": ["cditem"],
    "cdcurracc": ["cdcurraccdesc", "prcurraccpersonalinfo", "prcurracccommunication", "prcurraccpostaladdress", "cdcity", "cdpricegroup", "cdpaymentplan", "cdsalesperson"],
    "cdcurraccdesc": ["cdcurracc"],
    "prcurraccpersonalinfo": ["cdcurracc"],
    "prcurracccommunication": ["cdcurracc"],
    "prcurraccpostaladdress": ["cdcurracc", "cdcity", "cddistrict", "cdstate", "cdcountrydesc"],
    "cdcurraccattributedesc": ["cdcurracc"],
    "cdcity": ["cdcitydesc", "cdcountrydesc", "cdstate"],
    "cdcitydesc": ["cdcity"],
    "cddistrict": ["cddistrictdesc", "cdcity"],
    "cddistrictdesc": ["cddistrict"],
    "cdstate": ["cdstatedesc", "cdcountrydesc"],
    "cdstatedesc": ["cdstate"],
    "cdcountrydesc": [],
    "cdoffice": ["cdofficedesc"],
    "cdofficedesc": ["cdoffice"],
    "cdwarehouse": ["cdwarehousedesc", "cdoffice"],
    "cdwarehousedesc": ["cdwarehouse"],
    "cdsalesperson": ["cdcurracc"],
    "cdpricegroup": ["cdpricegroupdesc"],
    "cdpricegroupdesc": ["cdpricegroup"],
    "cdpaymentplan": ["cdpaymentplandesc"],
    "cdpaymentplandesc": ["cdpaymentplan"],
    "cdcostofgoodssoldperiod": [],
    "dfmonthlyturnovertarget": ["cdoffice", "cdsalesperson"],
    "dfstoretotaldiscountauthority": ["cdoffice"],
    "pramountrulebracket": []
}

def build_and_index_schema(
    schema_path: str = "schema.json",
    db_path: str = "./schema_vector_db",
    collection_name: str = "nebim_34_tables"
):
    with open(schema_path, "r", encoding="utf-8") as f:
        schema_data = json.load(f)

    client = chromadb.PersistentClient(path=db_path)
    
    collection = client.get_or_create_collection(
        name=collection_name,
        embedding_function=embedding_fn,
        metadata={"hnsw:space": "cosine"}
    )

    documents, metadatas, ids = [], [], []
    print("🔄 Türkçe Vektör Modeli ve Graf Haritası Yükleniyor...")

    for table_name, table_info in schema_data.items():
        table_desc = table_info.get("aciklama", "")
        cols = table_info.get("sutunlar", [])
        fks = NEBIM_GRAPH.get(table_name, [])

        col_str = ", ".join([f"{c.get('sutun')} ({c.get('aciklama')})" for c in cols])

        doc_text = (
            f"Tablo Adı: {table_name}\n"
            f"İşlevi: {table_desc}\n"
            f"Sütunlar: {col_str}\n"
            f"İlişkiler: {', '.join(fks)}"
        )

        documents.append(doc_text)
        metadatas.append({"table_name": table_name, "foreign_keys_json": json.dumps(fks)})
        ids.append(table_name)

    collection.upsert(documents=documents, metadatas=metadatas, ids=ids)
    
    # Grafı güvenli şekilde yazıyoruz
    with open("schema_graph.json", "w", encoding="utf-8") as f:
        json.dump(NEBIM_GRAPH, f, ensure_ascii=False, indent=2)

    print("✅ SUCCESS: İndeksleme ve Graf Kurulumu Tamamlandı!")

if __name__ == "__main__":
    build_and_index_schema()