import json
from pathlib import Path

STORE_PATH = Path("data/structured_store.json")

def save_items(items: dict):
    existing = load_all()
    for category in ["decisions", "rules", "warnings"]:
        existing.setdefault(category, [])
        existing[category].extend(items.get(category, []))
    with open(STORE_PATH, "w", encoding="utf-8") as f:
        json.dump(existing, f, ensure_ascii=False, indent=2)

def load_all() -> dict:
    if not STORE_PATH.exists():
        return {"decisions": [], "rules": [], "warnings": []}
    with open(STORE_PATH, encoding="utf-8") as f:
        return json.load(f)

def query_items(category: str, keyword: str = "") -> list:
    data = load_all()
    items = data.get(category, [])
    
    if not keyword:
        return items
    
    # מילות עצירה — אם השאלה מכילה רק מילים כלליות, תחזיר הכל
    stop_words = ["רשימה", "כל", "תני", "תן", "מה", "אילו", "יש", "list", "all", "show"]
    words = keyword.lower().split()
    meaningful_words = [w for w in words if w not in stop_words]
    
    if not meaningful_words:
        return items
    
    # חיפוש רק במילים משמעותיות
    results = []
    for item in items:
        item_text = json.dumps(item, ensure_ascii=False).lower()
        if any(w in item_text for w in meaningful_words):
            results.append(item)
    
    return results if results else items  # אם לא נמצא כלום — תחזיר הכל