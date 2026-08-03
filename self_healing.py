import re
import time  # Bekleme için eklendi
import psycopg2
from psycopg2 import extras


def clean_sql_output(raw_sql: str) -> str:
    """LLM çıktısındaki markdown (```sql ...) temizliğini yapar."""
    clean = re.sub(r"```sql", "", raw_sql, flags=re.IGNORECASE)
    clean = re.sub(r"```", "", clean)
    return clean.strip()


def run_self_healing_pipeline(
    user_query: str,
    system_prompt: str,
    db_config: dict,
    call_llm_func,
    max_retries: int = 3,  # Rate Limit aşılmaması için 3 idealdir
):
    """3 Adımlı Gelişmiş ve Rate-Limit Korumalı Self-Healing Pipeline."""
    full_prompt = f"{system_prompt}\n\nKullanıcı Sorusu: {user_query}\nSQL:"
    current_sql = ""
    last_error = ""

    for attempt in range(1, max_retries + 1):
        try:
            if attempt == 1:
                raw_response = call_llm_func(full_prompt)
            else:
                # Groq TPM (Tokens Per Minute) limitini aşmamak için minik bekleme
                time.sleep(1.5)

                healing_prompt = (
                    f"{system_prompt}\n\n"
                    f"KULLANICI SORUSU: {user_query}\n\n"
                    f"=== HATA ALINAN DENEME ({attempt - 1}/{max_retries}) ===\n"
                    f"HATALI SQL:\n{current_sql}\n\n"
                    f"POSTGRESQL HATA MESAJI:\n{last_error}\n\n"
                    f"DÜZELTME TALİMATI:\n"
                    f"Yukarıdaki PostgreSQL hata mesajını dikkatle incele ve düzeltilmiş SQL'i ver.\nSQL:"
                )
                raw_response = call_llm_func(healing_prompt)

            current_sql = clean_sql_output(raw_response)

            # Veritabanı Testi
            conn = psycopg2.connect(**db_config)
            cursor = conn.cursor(cursor_factory=extras.RealDictCursor)
            cursor.execute(current_sql)

            data = cursor.fetchall() if cursor.description else []
            cursor.close()
            conn.close()

            return current_sql, [dict(row) for row in data], attempt, ""

        except Exception as e:
            last_error = str(e)

    return current_sql, None, max_retries, last_error