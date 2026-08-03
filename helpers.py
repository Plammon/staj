import re
import ollama

def sql_guvenli_mi(sql_sorgusu):
    yasakli_komutlar = [
        r"\bDROP\b", r"\bDELETE\b", r"\bTRUNCATE\b", r"\bUPDATE\b", 
        r"\bINSERT\b", r"\bALTER\b", r"\bGRANT\b", r"\bREVOKE\b"
    ]
    if not sql_sorgusu.strip().upper().startswith("SELECT"):
        return False, "Sorgu bir SELECT sorgusu değil!"
        
    for komut in yasakli_komutlar:
        if re.search(komut, sql_sorgusu, re.IGNORECASE):
            komut_adi = komut.replace(r"\b", "")
            return False, f"Güvenlik İhlali: Sorgu yasaklı '{komut_adi}' komutunu içeriyor!"
            
    return True, "Güvenlik Onaylandı"


def kategori_tespit_et(kullanici_sorusu, mevcut_kategoriler):
    soru_lower = kullanici_sorusu.lower()

    kategori_sozlugu = {
        "Elektronik": ["tablet", "bilgisayar", "telefon", "laptop", "bulaşık makinesi", "televizyon", "kulaklık", "elektronik", "cihaz"],
        "Gıda": ["et", "kıyma", "yemek", "yiyecek", "gıda", "restoran", "tavuk", "süt", "peynir"],
        "Yazılım/SaaS": ["yazılım", "saas", "kod", "program", "uygulama", "sistem"]
    }

    for kat_adi, kelimeler in kategori_sozlugu.items():
        if any(kelime in soru_lower for kelime in kelimeler):
            if kat_adi in mevcut_kategoriler:
                return kat_adi
            else:
                return "YOK"

    return mevcut_kategoriler[0] if mevcut_kategoriler else "YOK"


def yaniti_dogallastir(kullanici_sorusu, veritabani_sonuclari):
    if not veritabani_sonuclari:
        return "Aradığınız kriterlere uygun aktif bir KOBİ veya ürün kaydı bulunamadı."

    kobi_listesi_str = ", ".join([f"{item['kobi_adi']} ({item.get('sehir', 'Şehir Belirtilmemiş')})" for item in veritabani_sonuclari])

    naturalizer_prompt = f"""
Sen şirket içi bilgi asistanısın.
Kullanıcının aradığı ürüne/kategoriye uygun KOBİ'ler bulundu.

Kullanıcı Sorusu: "{kullanici_sorusu}"
Bulunan KOBİ'ler: {kobi_listesi_str}

KURALLAR:
1. Sadece listede yazan KOBİ adını ve şehrini kullanarak kullanıcıya nazikçe yönlendirme yap.
2. "Ankara'da bulunan Anadolu Gıda ile iletişime geçebilirsiniz." gibi DÜZ METIN TEK BIR CÜMLE kur.
3. KESİNLİKLE JSON, SÜSLÜ PARANTEZ VE KÖŞELİ PARANTEZ KULLANMA!
"""

    response = ollama.chat(
        model='qwen2.5-coder:1.5b',
        messages=[
            {"role": "system", "content": naturalizer_prompt},
            {"role": "user", "content": "Düz metin yanıt:"}
        ]
    )
    
    return response['message']['content'].strip()