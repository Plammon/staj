import json
import re
import time
from datetime import datetime
import streamlit as st
from self_healing import run_self_healing_pipeline
from text_to_sql import (
    DB_CONFIG,
    MODEL_NAME,
    SYSTEM_PROMPT,
    call_llm,
    client,
)

# ---------------------------------------------------------
# SAYFA KONFİGÜRASYONU
# ---------------------------------------------------------
st.set_page_config(
    page_title="Nebim V3 Text-to-SQL Asistanı",
    page_icon="🤖",
    layout="wide",
)

# ---------------------------------------------------------
# 1. HIZLI NİYET TESPİTİ
# ---------------------------------------------------------
SQL_KEYWORDS = [
    "ürün", "satış", "müşteri", "depo", "stok", "cari", "ciro", "fatura",
    "şirket", "kobi", "miktar", "fiyat", "tutar", "sipariş", "hasılat", "maliyet",
    "firma", "firmaların", "sektör", "tekstil", "gıda",
    "product", "item", "table", "tablo", "kolon", "sütun", "data", "veri",
    "listele", "getir", "kaç tane", "en çok", "en az", "toplam", "hangisi",
    "hangileri", "göster", "ver", "bul", "ne", "nedir", "listesi", "ad", "adı",
    "isim", "ismini", "isimleri"
]

def classify_intent(user_query: str) -> str:
    query_lower = user_query.lower()
    if any(kw in query_lower for kw in SQL_KEYWORDS):
        return "SQL"
    return "GENERAL"

# ---------------------------------------------------------
# 2. CONTEXT & SLIDING WINDOW (SON 10 ADIM)
# ---------------------------------------------------------
def compress_history(history_list: list, max_turns: int = 10) -> str:
    compressed = []
    recent_history = history_list[-max_turns:]
    for item in recent_history:
        q = item.get("question", "")
        raw_sql = item.get("sql", "")
        clean_sql = re.sub(r'\s+', ' ', raw_sql).strip()
        compressed.append([q, clean_sql])
    return json.dumps(compressed, ensure_ascii=False)

# ---------------------------------------------------------
# 3. GENEL SOHBET & ANLIK YANITLAYICI
# ---------------------------------------------------------
def generate_general_response(user_query: str) -> str:
    query_lower = user_query.lower()
    if any(k in query_lower for k in ["tarih", "ayın kaçı", "hangi gün", "bugün günlerden", "saat kaç"]):
        tr_months = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
        now = datetime.now()
        return f"📅 Bugün **{now.day} {tr_months[now.month - 1]} {now.year}** (Saat: **{now.strftime('%H:%M')}**)."
    
    if "hava" in query_lower:
        return "☀️ Ben ERP veritabanı asistanınım, veritabanı durumlarını söyleyebilirim! Başka nasıl yardımcı olayım?"

    now_str = datetime.now().strftime("%d.%m.%Y %H:%M")
    chat_prompt = f"""Sen Nebim V3 ERP sistemine entegre samimi ve akıllı bir asistansın.
Tarih/Saat: {now_str}
Kullanıcıya nazik, kısa ve dostça Türkçe cevap ver.
Kullanıcı: {user_query}
Asistan:"""

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": chat_prompt}],
            temperature=0.4
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Üzgünüm, bir hata oluştu: {str(e)}"

# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------
with st.sidebar:
    st.title("⚙️ Sistem Mimarisi")
    st.markdown("---")
    st.markdown(f"**Model:** `{MODEL_NAME}` (Groq)")
    st.markdown(f"**Veritabanı:** `{DB_CONFIG['dbname']}` (PostgreSQL)")
    st.markdown("**Mimari:** 5-Step Self-Healing + Dynamic Debug View")
    st.markdown("---")
    
    if st.button("🗑️ Sohbet Geçmişini Temizle", use_container_width=True):
        st.session_state.messages = []
        st.session_state.json_history = []
        st.rerun()

# ---------------------------------------------------------
# MAIN UI
# ---------------------------------------------------------
st.title("💬 Nebim V3 ERP Text-to-SQL Asistanı")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "json_history" not in st.session_state:
    st.session_state.json_history = []

# Eski Mesajları Ekrana Basma
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        
        # SQL Sorgusunu Ekrana Bas
        if "sql" in message and message["sql"]:
            st.markdown("### 🔍 Üretilen SQL Sorgusu:")
            st.code(message["sql"], language="sql")
            
        # Başarılı Cevap/Veri Tablosunu Ekrana Bas
        if "data" in message and message["data"] is not None:
            st.markdown("### 📊 Bulunan Sonuçlar:")
            if len(message["data"]) > 0:
                st.dataframe(message["data"])
            else:
                st.info("ℹ️ Sorgu çalıştı ancak veritabanında bu kriterlere uygun kayıt bulunamadı.")
                
        # Hata Mesajını Ekrana Bas
        if "error" in message and message["error"]:
            st.markdown("### 💥 PostgreSQL Hata Detayı:")
            st.code(message["error"], language="text")

# ---------------------------------------------------------
# SOHBET AKIŞI
# ---------------------------------------------------------
if user_input := st.chat_input("Nebim V3 veritabanı veya genel bir soru sorun..."):
    
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        intent = classify_intent(user_input)
        
        if intent == "GENERAL":
            with st.spinner("Yanıt hazırlanıyor..."):
                reply = generate_general_response(user_input)
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})
        else:
            with st.spinner("SQL üretiliyor ve veritabanı sorgulanıyor..."):
                start_time = time.time()
                
                current_prompt = SYSTEM_PROMPT
                if st.session_state.json_history:
                    compact_context = compress_history(st.session_state.json_history, max_turns=10)
                    current_prompt += f"\n\n=== SOHBET GEÇMİŞİ ===\n{compact_context}\n"
                
                final_sql, db_data, attempt_count, last_error = run_self_healing_pipeline(
                    user_query=user_input,
                    system_prompt=current_prompt,
                    db_config=DB_CONFIG,
                    call_llm_func=call_llm,
                    max_retries=5
                )
                
                elapsed = round(time.time() - start_time, 2)
            
            # --- BAŞARILI DURUM ---
            if db_data is not None:
                note = f"🛠️ **{attempt_count}. denemede self-heal edildi**" if attempt_count > 1 else "⚡ **İlk denemede çalıştı**"
                header_msg = f"✅ Sorgu başarıyla tamamlandı! ({note} | **{len(db_data)}** satır | **{elapsed}s**)"
                
                st.markdown(header_msg)
                
                # 1. QUERY'Yİ DÖNDÜR
                st.markdown("### 🔍 Üretilen SQL Sorgusu:")
                st.code(final_sql, language="sql")
                
                # 2. BULUNAN CEVABI DÖNDÜR
                st.markdown("### 📊 Bulunan Sonuçlar:")
                if len(db_data) > 0:
                    st.dataframe(db_data)
                else:
                    st.info("ℹ️ Sorgu veritabanında çalıştı ancak sonuç kümesi boş döndü (0 kayıt).")
                
                st.session_state.json_history.append({"question": user_input, "sql": final_sql, "status": "SUCCESS"})
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": header_msg,
                    "sql": final_sql,
                    "data": db_data
                })
                
            # --- BAŞARISIZ DURUM ---
            else:
                header_msg = f"❌ Sorgu {attempt_count} kez self-heal denenmesine rağmen çalıştırılamadı."
                st.markdown(header_msg)
                
                # 1. DENENEN QUERY'Yİ DÖNDÜR
                st.markdown("### 🚨 Son Denenen Hatalı SQL Sorgusu:")
                st.code(final_sql, language="sql")
                
                # 2. ALINAN HATA CEVABINI DÖNDÜR
                st.markdown("### 💥 PostgreSQL Hata Mesajı:")
                st.code(last_error, language="text")
                
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": header_msg,
                    "sql": final_sql,
                    "error": last_error
                })