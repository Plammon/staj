import json
import os

def load_static_schema(json_path="schema.json") -> str:
    """schema.json dosyasından statik şema bilgisini okur ve prompt metnine çevirir."""
    if not os.path.exists(json_path):
        return "⚠️ UYARI: schema.json dosyası bulunamadı!"

    with open(json_path, "r", encoding="utf-8") as f:
        schema_data = json.load(f)

    prompt = "VERİ SÖZLÜĞÜ (DATA DICTIONARY - STATİK):\n\n"
    
    for table_name, table_info in schema_data.items():
        # Sadece sorgularda kritik olan ana tabloları veya tüm tabloları ekleyebiliriz
        prompt += f"### Tablo: {table_name}\n"
        sutunlar = table_info.get("sutunlar", [])
        for col in sutunlar:
            col_name = col.get("sutun")
            dtype = col.get("tip")
            prompt += f"   - {col_name} ({dtype})\n"
        prompt += "\n"

    # Statik İlişki Kuralları (Foreign Keys)
    prompt += """TABLOLAR ARASI TEMEL İLİŞKİLER (FOREIGN KEYS):
- `trstock.curracccode` -> `cdcurracc.curracccode` & `trstock.curracctypecode` -> `cdcurracc.curracctypecode`
- `cdcurracc.curracccode` -> `cdcurraccdesc.curracccode` & `cdcurracc.curracctypecode` -> `cdcurraccdesc.curracctypecode`
- `trstock.itemcode` -> `cditem.itemcode` & `trstock.itemtypecode` -> `cditem.itemtypecode`
- `cditem.itemcode` -> `cditemdesc.itemcode` & `cditem.itemtypecode` -> `cditemdesc.itemtypecode`
"""
    return prompt