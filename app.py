import pandas as pd
import streamlit as st
from db_connection import execute_postgres_query
from text_to_sql import generate_sql_query, self_heal_sql_query

st.set_page_config(page_title="Nebim V3 Text-to-SQL", layout="wide")
st.title("Nebim V3 Text-to-SQL Asistanı")

# Otomatik sistem parametreleri
AUTO_TOP_K = 4
AUTO_MAX_DEPTH = 2

user_query = st.text_input(
    "Sorgulamak istediğiniz soruyu girin:",
    "İstanbul veya Ankara şehirlerinde bulunan VIP müşterilerin satın aldığı"
    " ürünlerin Türkçe adlarını, müşteri unvanlarını ve toplam satış"
    " miktarlarını (out_qty1) en yüksek miktara göre sıralayıp ilk 5 kaydı"
    " listeleyin.",
)

if st.button("Sorguyu Çalıştır"):
    with st.spinner("SQL Sorgusu Üretiliyor..."):
        # top_k ve max_depth parametreleri otomatik gönderiliyor
        sql_query, selected_tables = generate_sql_query(
            user_query, top_k=AUTO_TOP_K, max_depth=AUTO_MAX_DEPTH
        )

    st.write(f"**Seçilen Tablolar:** `{selected_tables}`")

    # Self-Healing çalıştırma döngüsü
    max_retries = 3
    current_retry = 0
    success = False
    df = None

    while current_retry < max_retries and not success:
        try:
            df = execute_postgres_query(sql_query)
            success = True
        except Exception as e:
            error_msg = str(e)
            current_retry += 1
            st.warning(
                f"⚠️ SQL Hatası alındı. Self-Healing çalışıyor... (Deneme"
                f" {current_retry}/{max_retries})\nHata: {error_msg}"
            )

            sql_query = self_heal_sql_query(
                user_query=user_query,
                failed_sql=sql_query,
                error_message=error_msg,
                selected_tables=selected_tables,
            )

    if success:
        st.success("Sorgu Başarıyla Çalıştırıldı!")
        st.code(sql_query, language="sql")
        st.dataframe(df)
    else:
        st.error(
            "❌ Self-Healing maksimum deneme sayısına ulaştı, sorgu"
            " düzeltilemedi."
        )