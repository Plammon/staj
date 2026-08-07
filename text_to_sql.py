import os
import re
from groq import Groq
from search_rag_dfs import get_dynamic_schema_by_rag_dfs

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# ─── FEW-SHOT (X-SHOT) ÖRNEKLERİ ──────────────────────────────────────────────
FEW_SHOT_EXAMPLES = """
<few_shot_examples>
Örnek 1:
Soru: "En çok satış yapılan 3 müşterinin unvanı ve toplam satış miktarı nedir?"
SQL:
SELECT "cdcurracc"."fullname" AS "Müşteri Unvanı", SUM("trstock"."out_qty1") AS "Toplam Satış"
FROM "trstock"
INNER JOIN "cdcurracc" ON "trstock"."curracccode" = "cdcurracc"."curracccode"
WHERE "trstock"."transtypecode" = 1
GROUP BY "cdcurracc"."fullname"
ORDER BY SUM("trstock"."out_qty1") DESC
LIMIT 3;

Örnek 2:
Soru: "İzmir'deki müşterilerin aldığı ürün isimleri ve satış miktarları nedir?"
SQL:
SELECT "cditemdesc"."itemdescription" AS "Ürün Adı", "cdcurracc"."fullname" AS "Müşteri", SUM("trstock"."out_qty1") AS "Miktar"
FROM "trstock"
INNER JOIN "cdcurracc" ON "trstock"."curracccode" = "cdcurracc"."curracccode"
INNER JOIN "prcurraccpostaladdress" ON "cdcurracc"."curracccode" = "prcurraccpostaladdress"."curracccode"
INNER JOIN "cdcitydesc" ON "prcurraccpostaladdress"."citycode" = "cdcitydesc"."citycode" AND "cdcitydesc"."langcode" = 'TR'
INNER JOIN "cditem" ON "trstock"."itemcode" = "cditem"."itemcode"
INNER JOIN "cditemdesc" ON "cditem"."itemcode" = "cditemdesc"."itemcode" AND "cditemdesc"."langcode" = 'TR'
WHERE "trstock"."transtypecode" = 1 AND "cdcitydesc"."citydescription" ILIKE '%İzmir%'
GROUP BY "cditemdesc"."itemdescription", "cdcurracc"."fullname"
ORDER BY SUM("trstock"."out_qty1") DESC;
</few_shot_examples>
"""


def clean_sql_output(raw_sql: str) -> str:
    clean_sql = raw_sql.replace("```sql", "").replace("```", "").strip()
    clean_sql = (
        clean_sql.replace('"dbo".', "")
        .replace("dbo.", "")
        .replace('"public".', "")
    )
    return clean_sql


def generate_sql_query(
    user_query: str, top_k: int = 3, max_depth: int = 1
) -> tuple[str, list[str]]:
    """Tek geçişli ilk SQL üretimi"""
    dynamic_schema_prompt, selected_tables = get_dynamic_schema_by_rag_dfs(
        user_query=user_query, top_k=top_k, max_depth=max_depth
    )

    system_prompt = f"""<role_and_objective>
Sen Nebim V3 veritabanı yapısına hakim, kıdemli bir PostgreSQL Veritabanı Uzmanısın.
</role_and_objective>

<database_context>
<dynamic_schema>
{dynamic_schema_prompt}
</dynamic_schema>
</database_context>

{FEW_SHOT_EXAMPLES}

<postgresql_rules>
1. **ŞEMA ÖN EKİ YASAKDIR**: "dbo." VEYA "public." EKLEME!
2. **Quoting**: Tablo ve kolon isimlerini çift tırnak (" ") içinde yaz.
3. **Schema Restrictions**: Şemada olmayan tablo/kolon uydurma.
4. **ŞEHİR KURALI**: "cdcurracc" içinde "city" kolonu YOKTUR. Müşteri adresi için "prcurraccpostaladdress" -> "cdcitydesc"."citydescription" kullan.
5. **ÜRÜN İSİMLERİ**: "cditemdesc"."itemdescription" kullan ve WHERE "cditemdesc"."langcode" = 'TR' ekle.
6. **SATIŞLAR**: SUM("trstock"."out_qty1") ve WHERE "trstock"."transtypecode" = 1 kullan.
</postgresql_rules>

<output_formatting>
SADECE çalıştırılabilir saf PostgreSQL kodu ver. Açıklama ekleme.
</output_formatting>"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_query},
        ],
        temperature=0.0,
    )

    return clean_sql_output(response.choices[0].message.content), selected_tables


def self_heal_sql_query(
    user_query: str,
    failed_sql: str,
    error_message: str,
    selected_tables: list[str],
) -> str:
    """Self-Healing: Hata alan SQL'i LLM'e geri verip düzelttirme döngüsü"""
    print(
        f"\n[SELF-HEAL] 🚑 Hata Algılandı! LLM Sorguyu Onarıyor...\nHata: {error_message}"
    )

    heal_prompt = f"""Daha önce ürettiğin PostgreSQL sorgusu veritabanında çalıştırılırken HATA ALDI.

Kullanıcı Sorusu: {user_query}
Hatalı SQL Sorgusu:
{failed_sql}

Veritabanının Döndürdüğü Hata Mesajı:
{error_message}

KURAL VE TALİMATLAR:
1. Hata mesajını dikkatlice analiz et (örn: Olmayan kolon/tablo kullanımı, sentaks hatası).
2. "cdcurracc.city" hatası aldıysan "prcurraccpostaladdress" VE "cdcitydesc" tablolarını JOIN et!
3. Yanıtında SADECE düzeltilmiş, çalıştırılabilir saf PostgreSQL kodu ver. Açıklama yazma.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "Sen SQL Hata Düzeltme Uzmanısın. Hatalı sorguları PostgreSQL standartlarına ve şemaya uygun şekilde onarırsın.",
            },
            {"role": "user", "content": heal_prompt},
        ],
        temperature=0.0,
    )

    return clean_sql_output(response.choices[0].message.content)