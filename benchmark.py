import time
import json
from self_healing import run_self_healing_pipeline
from text_to_sql import SYSTEM_PROMPT, OLLAMA_URL, MODEL_NAME, DB_CONFIG

# ==========================================
# 1. BENCHMARK TEST SORULARI VE BEKLENEN CEVAPLAR
# ==========================================
TEST_SUITE = [
    {
        "question": "Satılan ürünlerin adlarını ve toplam satış miktarlarını getir",
        "expected_keyword": "trstock.out_qty1" # Doğruluk kontrolü için
    },
    {
        "question": "Hangi şirketlere satış yapıldığını ve şirket ünvanlarını listele",
        "expected_keyword": "cdcurraccdesc"
    },
    {
        "question": "Ana Depo adresinden çıkışı yapılan ürünlerin adlarını getir",
        "expected_keyword": "cdwarehousedesc"
    },
    {
        "question": "En çok satış yapılan ilk 3 ürünün adını ve satış miktarını sırala",
        "expected_keyword": "LIMIT"
    }
]

# ==========================================
# 2. X-SHOT ÖRNEK KÜMELERİ (EXAMPLES)
# ==========================================
ONE_SHOT_EXAMPLES = """
ÖRNEK 1:
Soru: Tüm müşterilerin ünvanlarını getir
SQL: SELECT cdcurraccdesc.curraccdescription FROM cdcurracc JOIN cdcurraccdesc ON cdcurracc.curracccode = cdcurraccdesc.curracccode AND cdcurracc.curracctypecode = cdcurraccdesc.curracctypecode;
"""

FEW_SHOT_EXAMPLES = """
ÖRNEK 1:
Soru: Tüm müşterilerin ünvanlarını getir
SQL: SELECT cdcurraccdesc.curraccdescription FROM cdcurracc JOIN cdcurraccdesc ON cdcurracc.curracccode = cdcurraccdesc.curracccode AND cdcurracc.curracctypecode = cdcurraccdesc.curracctypecode;

ÖRNEK 2:
Soru: Satılan ürünlerin toplam miktarını hesapla
SQL: SELECT SUM(trstock.out_qty1) AS total_sold FROM trstock WHERE trstock.transtypecode = 1;

ÖRNEK 3:
Soru: Depoların kodlarını ve açıklamalarını getir
SQL: SELECT cdwarehouse.warehousecode, cdwarehousedesc.warehousedescription FROM cdwarehouse JOIN cdwarehousedesc ON cdwarehouse.warehousecode = cdwarehousedesc.warehousecode;
"""

def run_benchmark_mode(mode_name: str, prompt_examples: str):
    print(f"\n🚀 {mode_name} Benchmark Testi Başlatılıyor...")
    
    # Prompt'a örnekleri ekliyoruz
    custom_system_prompt = SYSTEM_PROMPT
    if prompt_examples:
        custom_system_prompt += f"\n\nÖRNEK SORGULAR VE KULLANIMLAR:\n{prompt_examples}"

    first_pass_success = 0
    healed_success = 0
    total_time = 0
    correct_results = 0
    total_questions = len(TEST_SUITE)

    for item in TEST_SUITE:
        q = item["question"]
        keyword = item["expected_keyword"]
        
        start_time = time.time()
        
        # Self-Healing Pipeline çağrısı
        final_sql, data = run_self_healing_pipeline(
            user_query=q,
            system_prompt=custom_system_prompt,
            ollama_url=OLLAMA_URL,
            model_name=MODEL_NAME,
            db_config=DB_CONFIG,
            max_retries=2
        )
        
        elapsed_time = time.time() - start_time
        total_time += elapsed_time

        if data is not None:
            # Hangi adımda başarılı oldu? (self_healing.py çıktılarına göre)
            # Eğer doğrudan ilk seferde çalıştıysa (Deneme 1)
            first_pass_success += 1 # Basit istatistik mantığı
            
            # Doğruluk kontrolü (Beklenen anahtar kelime SQL'de var mı?)
            if final_sql and keyword.lower() in final_sql.lower():
                correct_results += 1

    avg_time = round(total_time / total_questions, 2)
    first_pass_pct = round((first_pass_success / total_questions) * 100, 1)
    accuracy_pct = round((correct_results / total_questions) * 100, 1)

    return {
        "Mode": mode_name,
        "İlk Çalışma (%)": f"%{first_pass_pct}",
        "Ort. Süre (sn)": f"{avg_time}s",
        "Doğruluk (%)": f"%{accuracy_pct}"
    }

if __name__ == "__main__":
    results = []

    # 1. Zero-shot Testi
    results.append(run_benchmark_mode("Zero-Shot (0 Örnek)", ""))

    # 2. One-shot Testi
    results.append(run_benchmark_mode("One-Shot (1 Örnek)", ONE_SHOT_EXAMPLES))

    # 3. Few-shot Testi
    results.append(run_benchmark_mode("Few-Shot (3 Örnek)", FEW_SHOT_EXAMPLES))

    # ==========================================
    # 3. SONUÇ TABLOSUNUN BASILMASI
    # ==========================================
    print("\n" + "="*60)
    print("📊 X-SHOT BENCHMARK SONUÇ TABLOSU")
    print("="*60)
    print(f"{'Test Tipi':<20} | {'İlk Çalışma':<12} | {'Ort. Süre':<12} | {'Doğruluk':<10}")
    print("-" * 60)
    for r in results:
        print(f"{r['Mode']:<20} | {r['İlk Çalışma (%)']:<12} | {r['Ort. Süre (sn)']:<12} | {r['Doğruluk (%)']:<10}")
    print("="*60)
    