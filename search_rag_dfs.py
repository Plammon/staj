# search_rag_dfs.py
import json
import os
import chromadb
from chromadb.utils import embedding_functions
import streamlit as st


# --- ÖNBELLEKLEME (Streamlit açılışını anında yapan kısım) ---
@st.cache_resource
def load_rag_components(
    schema_path: str = "schema.json",
    graph_path: str = "schema_graph.json",
    db_path: str = "./schema_vector_db",
    collection_name: str = "nebim_34_tables",
):
    """Embedding modelini, ChromaDB koleksiyonunu ve JSON şemalarını

    RAM'de 1 kez önbelleğe alır. Streamlit artık anında açılır.
    """
    print(
        "[LOG] 🔄 RAG Bileşenleri (Embedding Modeli, ChromaDB, Şemalar) RAM'e Yükleniyor..."
    )

    # 1. JSON dosyalarını oku
    if not os.path.exists(schema_path):
        raise FileNotFoundError(f"❌ '{schema_path}' bulunamadı!")
    with open(schema_path, "r", encoding="utf-8") as f:
        schema_data = json.load(f)

    if not os.path.exists(graph_path):
        raise FileNotFoundError(f"❌ '{graph_path}' bulunamadı!")
    with open(graph_path, "r", encoding="utf-8") as f:
        graph_data = json.load(f)

    # 2. Türkçe Embedding Modeli (Yalnızca 1 kez yüklenir)
    embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="paraphrase-multilingual-MiniLM-L12-v2"
    )

    # 3. ChromaDB Bağlantısı
    client = chromadb.PersistentClient(path=db_path)
    collection = client.get_collection(
        name=collection_name, embedding_function=embedding_fn
    )

    print("[LOG] ✅ RAG Bileşenleri Başarıyla Yüklendi ve Önbelleğe Alındı.")
    return schema_data, graph_data, collection


def dfs_expand(
    seed_tables: list[str], graph: dict, max_depth: int = 1
) -> set[str]:
    """Tohum tablolardan başlayarak belirtilen derinliğe (max_depth) kadar DFS gezintisi yapar."""
    visited = set()

    def dfs(node: str, current_depth: int):
        if current_depth > max_depth or node not in graph:
            return

        visited.add(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                dfs(neighbor, current_depth + 1)

    for seed in seed_tables:
        dfs(seed, current_depth=0)

    return visited


def get_dynamic_schema_by_rag_dfs(
    user_query: str,
    top_k: int = 2,
    max_depth: int = 1,
    schema_path: str = "schema.json",
    graph_path: str = "schema_graph.json",
    db_path: str = "./schema_vector_db",
    collection_name: str = "nebim_34_tables",
) -> tuple[str, list[str]]:
    """Kullanıcı sorusuna göre RAG + DFS hibrit araması yapar."""
    # 1. Önbellekten hazır bileşenleri çek (Tekrar model/db yüklemez, anında döner)
    schema_data, graph_data, collection = load_rag_components(
        schema_path=schema_path,
        graph_path=graph_path,
        db_path=db_path,
        collection_name=collection_name,
    )

    # 2. RAG: En alakalı Tohum Tabloları Vektör Aramasıyla Bul
    results = collection.query(query_texts=[user_query], n_results=top_k)
    seed_tables = results["ids"][0] if results["ids"] else []

    # 3. DFS: Tohum Tablolardan Başlayıp Grafı Genişlet
    final_tables = dfs_expand(seed_tables, graph_data, max_depth=max_depth)

    # 4. Seçilen Tabloların Şemalarını Formatla
    formatted_schema_list = []

    for table_name in sorted(final_tables):
        if table_name not in schema_data:
            continue

        table_info = schema_data[table_name]
        desc = table_info.get("aciklama", "")
        cols = table_info.get("sutunlar", [])

        col_lines = []
        for c in cols:
            col_lines.append(f"  - {c.get('sutun')}: {c.get('aciklama', '')}")

        table_block = (
            f"TABLO: {table_name} ({desc})\nKOLONLAR:\n" + "\n".join(col_lines)
        )
        formatted_schema_list.append(table_block)

    dynamic_schema_prompt = "\n\n".join(formatted_schema_list)

    return dynamic_schema_prompt, list(final_tables)


# --- TEST VE DENEME BLOĞU ---
if __name__ == "__main__":
    test_query = "En çok satış yapılan müşterilerin unvanı ve ürünlerinin adları"

    print(f"🔍 TEST SORUSU: '{test_query}'\n" + "=" * 60)

    # Depth = 1 Testi
    schema_text_d1, tables_d1 = get_dynamic_schema_by_rag_dfs(
        test_query, top_k=2, max_depth=1
    )
    print(f"\n📍 DEPTH = 1 Seçilen Tablolar ({len(tables_d1)} Adet):")
    print(tables_d1)

    # Depth = 2 Testi
    schema_text_d2, tables_d2 = get_dynamic_schema_by_rag_dfs(
        test_query, top_k=3, max_depth=2
    )
    print(f"\n📍 DEPTH = 2 Seçilen Tablolar ({len(tables_d2)} Adet):")
    print(tables_d2)