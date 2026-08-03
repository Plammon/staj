import json
import os
from groq import Groq

# ---------------------------------------------------------
# GROQ & MODEL YAPILANDIRMASI
# ---------------------------------------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "YOUR_GROQ_API_KEY")
MODEL_NAME = "llama-3.3-70b-versatile"

client = Groq(api_key=GROQ_API_KEY)

DB_CONFIG = {
    "dbname": "staj_yeni",
    "user": "postgres",
    "password": "4658",
    "host": "localhost",
    "port": "5432",
}


def call_llm(prompt: str) -> str:
    """Groq API üzerinden LLM çağrısı yapar."""
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.0,
    )
    return response.choices[0].message.content.strip()


# ---------------------------------------------------------
# ULTRA KOMPAKT STATİK ŞEMA OKUYUCU (TOKEN TASARRUFLU)
# ---------------------------------------------------------
def get_static_schema_prompt(json_path="schema.json") -> str:
    if not os.path.exists(json_path):
        return ""

    with open(json_path, "r", encoding="utf-8") as f:
        schema_data = json.load(f)

    prompt_lines = ["VERİ SÖZLÜĞÜ (STATİK ŞEMA):"]
    for table_name, table_info in schema_data.items():
        cols = [col["sutun"] for col in table_info.get("sutunlar", [])]
        table_desc = table_info.get("aciklama", "")
        desc_str = f" [{table_desc}]" if table_desc else ""
        # Kolonları ve tabloları tek satırda kompakt birleştiriyoruz
        prompt_lines.append(f"• {table_name}{desc_str}: {', '.join(cols)}")

    prompt_lines.append("\nTABLOLAR ARASI İLİŞKİLER (FOREIGN KEYS):")
    prompt_lines.append(
        "- trstock.curracccode = cdcurracc.curracccode AND trstock.curracctypecode = cdcurracc.curracctypecode"
    )
    prompt_lines.append(
        "- cdcurracc.curracccode = cdcurraccdesc.curracccode AND cdcurracc.curracctypecode = cdcurraccdesc.curracctypecode"
    )
    prompt_lines.append(
        "- trstock.itemcode = cditem.itemcode AND trstock.itemtypecode = cditem.itemtypecode"
    )
    prompt_lines.append(
        "- cditem.itemcode = cditemdesc.itemcode AND cditem.itemtypecode = cditemdesc.itemtypecode"
    )
    prompt_lines.append("- trstock.warehousecode = cdwarehouse.warehousecode")
    prompt_lines.append(
        "- cdwarehouse.warehousecode = cdwarehousedesc.warehousecode"
    )

    return "\n".join(prompt_lines)


STATIC_SCHEMA = get_static_schema_prompt()

# ---------------------------------------------------------
# 5 KATMANLI KURUMSAL SYSTEM PROMPT (SADELEŞTİRİLMİŞ)
# ---------------------------------------------------------
SYSTEM_PROMPT = f"""
=== 1. ROLE DEFINITION ===
Sen PostgreSQL veritabanı yönetimi ve Nebim V3 ERP mimarisinde uzmanlaşmış senior bir Text-to-SQL mühendisisin.

=== 2. CLEAR TASKS ===
Görevin, kullanıcının Türkçe sorusunu aşağıdaki Veri Sözlüğü ve İş Kurallarına %100 uyarak tek bir çalıştırılabilir PostgreSQL SQL sorgusuna dönüştürmektir.

{STATIC_SCHEMA}

=== 3. EXPLICIT CONSTRAINTS & BUSINESS RULES ===
1. CARİ ÜNVAN BİRLEŞTİRME: 'cdcurracc' ile 'cdcurraccdesc' birleşirken: ON cdcurracc.curracccode = cdcurraccdesc.curracccode AND cdcurracc.curracctypecode = cdcurraccdesc.curracctypecode
2. ÜRÜN ADI BİRLEŞTİRME: 'cditem' ile 'cditemdesc' birleşirken: ON cditem.itemcode = cditemdesc.itemcode AND cditem.itemtypecode = cditemdesc.itemtypecode
3. HASILAT / SATIŞ HESAPLAMA: Satış/Ciro sorularında 'trstock.transtypecode = 1' filtresi ve SUM(trstock.out_qty1) ZORUNLUDUR.
4. ALIŞ / MALİYET HESAPLAMA: Alış sorularında 'trstock.transtypecode = 2' filtresi ve SUM(trstock.in_qty1) ZORUNLUDUR.
5. DOLGU/HİTAP KELİME FİLTRESİ: 'kral', 'dayı', 'abi', 'brotato chips' gibi hitap kelimelerini WHERE koşuluna EKLEME.
6. SADELİK: Gereksiz 'pr...' (fiyat/barkod) tablolarını JOIN etme.
7. SEKTÖR VE FİRMA ARAMALARI: 'tekstil firmaları' vb. aramalarda doğrudan 'cdcurracc.fullname ILIKE '%metin%'' veya 'cdcurraccdesc.curraccdescription ILIKE '%metin%'' kullan.

=== 4. FEW-SHOT EXAMPLES ===
ÖRNEK 1:
Soru: Depoların isimlerini listele.
SQL: SELECT cdwarehousedesc.warehousedescription FROM cdwarehouse JOIN cdwarehousedesc ON cdwarehouse.warehousecode = cdwarehousedesc.warehousecode;

ÖRNEK 2:
Soru: Tekstil ile ilgili firmaların listesini verir misin?
SQL: SELECT cdcurracc.curracccode, cdcurracc.fullname FROM cdcurracc WHERE cdcurracc.fullname ILIKE '%tekstil%';

=== 5. OUTPUT FORMATTING ===
- Yalnızca ve yalnızca çalıştırılabilir PostgreSQL SQL sorgusunu döndür.
- Açıklama, selamlama veya yorum satırı KESİNLİKLE ekleme.
"""