import json
import os
import time
from self_healing import run_self_healing_pipeline
from text_to_sql import SYSTEM_PROMPT, OLLAMA_URL, MODEL_NAME, DB_CONFIG

HISTORY_FILE = "chat_history.json"

# ==========================================
# 10 ADIMLI ARDIŞIK (CONTEXT GEREKTİREN) SOHBET SENARYOSU
# ==========================================
CONVERSATION_TURNS = [
    "En çok satış yapılan ilk 3 ürünü ve miktarını getir",
    "Bu ürünlerden en çok satılanının adını tek satırda listele",
    "Peki bu ürün hangi depodan çıkış yapılmış?",
    "Bu ürünleri satın alan şirketlerin ünvanlarını getir",
    "Sadece Keçiören Ticaret A.Ş. şirketine yapılan satışları listele",
    "Bu şirkete satılan ürünlerin toplam satış tutarı/miktarını hesapla",
    "Anadolu Tekstil Sanayi şirketine satılan ürün var mı?",
    "Satış yapılan tüm depoların adlarını ve kodlarını listele",
    "Ana Depo (Merkez) deposundan satılan tüm ürün adlarını getir",
    "Son olarak, şu ana kadar sorguladığımız tüm şirket adlarını tekrarsız listele"
]

def load_history():
    """Geçmiş JSON dosyasını okur."""
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def save_history(history_data):
    """Güncel geçmişi JSON dosyasına yazar."""
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history_data, f, indent=2, ensure_ascii=False)

def build_prompt_with_json_history(user_query: str, history: list) -> str:
    """
    Şefin Talimatı:
    Sıfır context yükler, sadece hafif JSON geçmişini prompt'a ekler.
    """
    prompt = SYSTEM_PROMPT
    
    if history:
        prompt += "\n\n=== ÖNCEKİ SOHBET GEÇMİŞİ (JSON FORMATINDA) ===\n"
        prompt += "Aşağıda kullanıcının daha önceki soruları ve veritabanında başarıyla çalışan SQL karşılıkları yer almaktadır:\n"
        prompt += json.dumps(history, ensure_ascii=False, indent=2)
        prompt += "\n=============================================\n"
        prompt += "Yukarıdaki geçmiş bağlamını (özellikle 'bu ürün', 'bu şirket' gibi zamirleri) dikkate alarak yeni soruyu yanıtla."

    return prompt

def run_context_overflow_test():
    print("🚀 10 Adımlı JSON History & Context Overflow Testi Başlatılıyor...\n")
    
    # Her test başında geçmişi sıfırlayalım
    if os.path.exists(HISTORY_FILE):
        os.remove(HISTORY_FILE)
    
    history = []
    total_tokens_saved_approx = 0

    for turn_idx, question in enumerate(CONVERSATION_TURNS, start=1):
        print("=" * 70)
        print(f"💬 [Soru {turn_idx}/10]: {question}")
        
        # 1. JSON History ile dinamik prompt oluştur
        current_prompt = build_prompt_with_json_history(question, history)
        
        # Context boyutu ölçümü (Karakter bazlı yaklaşık hesap)
        prompt_char_len = len(current_prompt)
        print(f"📏 Aktif Prompt Karakter Uzunluğu: {prompt_char_len} karakter")

        start_time = time.time()
        
        # 2. SQL'i üret ve Self-Healing döngüsünde çalıştır
        final_sql, data = run_self_healing_pipeline(
            user_query=question,
            system_prompt=current_prompt,
            ollama_url=OLLAMA_URL,
            model_name=MODEL_NAME,
            db_config=DB_CONFIG,
            max_retries=2
        )
        
        elapsed = round(time.time() - start_time, 2)

        # 3. Sonucu JSON History dosyasına kaydet
        turn_record = {
            "turn": turn_idx,
            "question": question,
            "sql": final_sql if final_sql else "BAŞARISIZ",
            "status": "SUCCESS" if data is not None else "FAILED",
            "row_count": len(data) if data is not None else 0
        }
        
        history.append(turn_record)
        save_history(history)
        
        print(f"⏱️ Süre: {elapsed}s | Durum: {turn_record['status']} | Dönen Satır: {turn_record['row_count']}")
        print("=" * 70 + "\n")

    print("\n✅ 10 Soruluk Ardışık Test Tamamlandı!")
    print(f"📁 Konuşma Geçmişi '{HISTORY_FILE}' Dosyasına Kaydedildi.")

if __name__ == "__main__":
    run_context_overflow_test()