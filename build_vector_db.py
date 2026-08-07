# build_vector_db.py
import json
import chromadb
from chromadb.utils import embedding_functions

# 1. Güncel schema.json'ı oku
with open("schema.json", "r", encoding="utf-8") as f:
    schema_data = json.load(f)

# 2. Embedding fonksiyonunu tanımla
embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="paraphrase-multilingual-MiniLM-L12-v2"
)

# 3. Sıfırdan temiz ChromaDB oluştur
client = chromadb.PersistentClient(path="./schema_vector_db")
collection = client.create_collection(
    name="nebim_34_tables", embedding_function=embedding_fn
)

documents = []
ids = []

# 4. Tablo adı + açıklamalarını vektörleştirmek üzere hazırla
for table_name, data in schema_data.items():
    desc = data.get("aciklama", "")
    # Tablo adı ve açıklamasını birleştirerek anlamsal aramayı güçlendiriyoruz
    doc_text = f"TABLO: {table_name}. AÇIKLAMA: {desc}"
    documents.append(doc_text)
    ids.append(table_name)

# 5. ChromaDB'ye ekle
collection.add(documents=documents, ids=ids)
print("✅ Vektör veritabanı başarıyla sıfırdan oluşturuldu!")