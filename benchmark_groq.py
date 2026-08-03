import time
import json
import psycopg2
from groq import Groq
from text_to_sql import GROQ_API_KEY, MODEL_NAME, DB_CONFIG, get_static_schema_prompt

client = Groq(api_key=GROQ_API_KEY)
schema_prompt = get_static_schema_prompt("schema.json")

# ---------------------------------------------------------
# TEST SORUSU VE BEKLENEN YAPI
# ---------------------------------------------------------
TEST_QUESTION = "Kral bana en çok ciro yapan ilk 3 şirketin unvanını ve toplam satış miktarını getir"

# ---------------------------------------------------------
# PROMPT ŞABLONLARI
# ---------------------------------------------------------

# 1. ZERO-SHOT PROMPT
zero_shot_prompt = f"""{schema_prompt}

Görevin, kullanıcının sorusunu PostgreSQL SQL sorgusuna dönüştürmektir. Sadece SQL döndür.

Soru: {TEST_QUESTION}
SQL:"""

# 2. ONE-SHOT PROMPT
one_shot_prompt = f"""{schema_prompt}

Görevin, kullanıcının sorusunu PostgreSQL SQL sorgusuna dönüştürmektir. Sadece SQL döndür.

ÖRNEN SORU:
Soru: En çok satan ürünün adını getir.
SQL: SELECT cditemdesc.itemdescription, SUM(trstock.out_qty1) AS toplam_satis FROM trstock JOIN cditem ON trstock.itemcode = cditem.itemcode AND trstock.itemtypecode = cditem.itemtypecode JOIN cditemdesc ON cditem.itemcode = cditemdesc.itemcode AND cditem.itemtypecode = cditemdesc.itemtypecode WHERE trstock.transtypecode = 1 GROUP BY cditemdesc.itemdescription ORDER BY toplam_satis DESC LIMIT 1;

GERÇEK SORU:
Soru: {TEST_QUESTION}
SQL:"""

# 3. FEW-SHOT PROMPT
few_shot_prompt = f"""{schema_prompt}

Görevin, kullanıcının sorusunu PostgreSQL SQL sorgusuna dönüştürmektir. Sadece SQL döndür.

ÖRNEK 1 (Basit Liste):
Soru: Depoların isimlerini listele.
SQL: SELECT cdwarehousedesc.warehousedescription FROM cdwarehouse JOIN cdwarehousedesc ON cdwarehouse.warehousecode = cdwarehousedesc.warehousecode;

ÖRNEK 2 (Arama Filtresi ve Hitap Temizleme):
Soru: Brotato chips bana eti markalı ürünlerin isimlerini getir.
SQL: SELECT cditemdesc.itemdescription FROM cditem JOIN cditemdesc ON cditem.itemcode = cditemdesc.itemcode AND cditem.itemtypecode = cditemdesc.itemtypecode WHERE cditemdesc.itemdescription ILIKE '%eti%';

ÖRNEK 3 (Ciro / Satış ve Cari Unvan):
Soru: En çok satış yapılan ilk 3 müşterinin ünvanı nedir?
SQL: SELECT cdcurraccdesc.curraccdescription, SUM(trstock.out_qty1) AS toplam_satis FROM trstock JOIN cdcurracc ON trstock.curracccode = cdcurracc.curracccode AND trstock.curracctypecode = cdcurracc.curracctypecode JOIN cdcurraccdesc ON cdcurracc.curracccode = cdcurraccdesc.curracccode AND cdcurracc.curracctypecode = cdcurraccdesc.curracctypecode WHERE trstock.transtypecode = 1 GROUP BY cdcurraccdesc.curraccdescription ORDER BY toplam_satis DESC LIMIT 3;

GERÇEK SORU:
Soru: {TEST_QUESTION}
SQL:"""

# ---------------------------------------------------------
# BENCHMARK FARKINI ÖLÇEN FONKSİYON
# ---------------------------------------------------------
def test_prompt_strategy(strategy_name: str, prompt_text: str):
    print(f"\n==========================================")
    print(f"🚀 TEST EDİLİYOR: {strategy_name}")
    print(f"==========================================")
    
    start_time = time.time()
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt_text}],
            temperature=0.0
        )
        sql_output = response.choices[0].message.content.strip()
        elapsed = round(time.time() - start_time, 3)
        
        # Markdown temizliği
        sql_clean = sql_output.replace("```sql", "").replace("```", "").strip()
        
        print(f"⏱️ Süre: {elapsed} saniye")
        print(f"📝 Üretilen SQL:\n{sql_clean}\n")
        
        # Veritabanında Çalıştırma Testi
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()
        cursor.execute(sql_clean)
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        
        print(f"✅ DB DURUMU: Başarılı ({len(rows)} satır döndü)")
        return elapsed, True, sql_clean
        
    except Exception as e:
        elapsed = round(time.time() - start_time, 3)
        print(f"❌ DB DURUMU: Hata Aldı -> {str(e)}")
        return elapsed, False, str(e)

# ---------------------------------------------------------
# TESTLERİ ÇALIŞTIRMA
# ---------------------------------------------------------
if __name__ == "__main__":
    test_prompt_strategy("Zero-Shot", zero_shot_prompt)
    test_prompt_strategy("One-Shot", one_shot_prompt)
    test_prompt_strategy("Few-Shot", few_shot_prompt)