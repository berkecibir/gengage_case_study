### 🎫 JIRA-102: "Eco-Friendly" Intent Extraction & Dynamic Filtering Implementation

**Context:**
Müşteri, ürün kataloğunda structured `is_eco_friendly` boolean flag'i olmadığı halde "çevre dostu" arama özelliğini Cuma gününe kadar istiyor. Mevcut `description` (long text) alanından niyet okuma yaparak dinamik bir çözüm sunacağız.

**Requirements:**
1.  **Intent Extraction:** Search API'mıza gelmeden önce kullanıcının query'sini preprocess edip; "çevre dostu", "sürdürülebilir", "doğa dostu" gibi keywordleri yakalayan bir logic ekleyelim.
2.  **Unstructured Search:** Eğer 'eco-friendly' niyeti (intent) algılanırsa; standart `name` search yerine `description` alanında şu keyword gruplarını arayacak bir filter layer ekleyelim:
    *   `Keywords`: ["geri dönüştürülmüş", "sürdürülebilir", "bambu", "atık", "doğal boya", "organik", "karbon ayak izi"]
3.  **UI Feedback:** Frontend tarafında, eğer bu filtre aktifse ürün kartının üzerine "Eco-Friendly Choice" badge'i dinamik olarak render edilsin.

**Technical Note:**
Prototipten referans alabilirsiniz. (Streamlit mockup'ta `extract_intent` fonksiyonuna bakınız). 
Orta vadede bu süreci LLM (GPT-4o/Claude) üzerinden bir `tagging_service` ile kalıcı hale getireceğiz, şimdilik pre-prod aşamasında keyword-based ilerliyoruz.

**Definition of Done:**
- [ ] "çevre dostu" sorgusu yapıldığında sadece ilgili açıklamaya sahip ürünler (Örn: Bamboo Zen Bed) geliyor.
- [ ] Performans kaybı yok (Regex optimizasyonu yapıldı).
- [ ] Unit testler ("eco" keyword test coverage) tamamlandı.
