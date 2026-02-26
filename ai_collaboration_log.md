# English
# AI Collaboration Log: Gengage Product Analyst Challenge

This log documents the collaboration between the Human (Analyst) and AI (Assistant) in building this prototype.

### Phase 1: Problem Decomposition
- **Human:** Explain the Gengage challenge. I need a Streamlit app to handle unstructured data for a furniture retailer.
- **AI:** Analyzed the requirements and suggested a 3-pillar approach: 1) JSON Catalog with hidden intent markers, 2) Streamlit app with `extract_intent` logic, 3) Communication artifacts (Email/Jira).
- **Decision:** Human decided to use Streamlit for its rapid prototyping speed and "Vibe Coding" compatibility.

### Phase 2: Implementation & "Vibe Coding"
- **Human:** Generate a 10-item JSON. Make sure at least 5 of them are "eco-friendly" but only through descriptions.
- **AI:** Created `catalog.json`. Used nuanced Turkish descriptions (e.g., "geri dönüştürülmüş plastik şişeler", "sürdürülebilir orman yönetimi").
- **Human:** Now create the Streamlit app. It should look "Premium" and have a clear separation between search and intent logic.
- **AI:** Wrote `app.py`. Implemented a custom CSS layer with glassmorphism and a dark theme. Added the `extract_intent` function as the core logic.

### Phase 3: Debugging & Refinement
- **Issue 1:** Standard search was overshadowing the eco-intent.
- **Fix:** Refined the logic so if an `eco_intent` is detected, it overrides the standard name search.
- **Issue 2 (False Positives):** User found that random strings like "sdfsdfeco" were triggering the eco-intent due to substring matching.
- **Fix:** Upgraded both the **Intent Extraction** and the **Product Filtering** layers to use **Regex Word Boundaries (`\b`)**. This ensures only whole-word matches are recognized, eliminating false positives while maintaining technical precision.
- **Human Insight:** Added an "Analyst Note" within the app to explicitly show the "Product Analyst" thinking behind the code.

### Phase 4: Hybrid Intent Engine (LLM Fallback)
- **Goal:** Upgrade "Good" to "Net Superior".
- **Human:** We need an AI-native signal. Keyword matching is good, but LLM fallback makes it robust.
- **AI Implementation:** 
    - Integrated `gpt-4o-mini` for semantic classification.
    - Implemented a "Cost-Aware" architecture: Keywords (Fast Path) → LLM (Fallback).
    - Added `@st.cache_data` to minimize API calls and latency.
- **Decision:** Added a manual "AI-Enhanced Search" toggle. This demonstrates a "Feature Flag" mindset and awareness of A/B testing possibilities.

### Phase 5: Production Readiness & Security
- **Human:** Secure the API key. It shouldn't be on GitHub.
- **AI:** Implemented `.streamlit/secrets.toml` for local development and added a robust `.gitignore` to prevent sensitive leaks.

### Phase 6: Scaling the Vision
- **Discussion:** How to move beyond keywords?
- **AI Suggestion:** Move toward Vector Embeddings or LLM-based categorization for long-term scalability.
- **Conclusion:** Incorporated this into the Final Video Script to demonstrate technical growth and product vision.



# Türkçe
# AI İş Birliği Günlüğü: Gengage Product Analyst Challenge
Bu günlük, bu prototipin oluşturulma sürecinde İnsan (Analist) ve Yapay Zeka (Asistan) arasındaki iş birliğini belgelemektedir.

### 1. Aşama: Problemi Parçalara Ayırma (Decomposition)
- **Analist:** Gengage challenge'ını tanımladı. Bir mobilya perakendecisi için yapılandırılmamış veriyi (unstructured data) işleyebilecek bir Streamlit uygulamasına ihtiyaç olduğunu belirtti.
- **AI:** Gereksinimleri analiz etti ve 3 ayaklı bir yaklaşım önerdi: 1) Gizli niyet göstergeleri içeren JSON Kataloğu, 2) `extract_intent` mantığına sahip Streamlit uygulaması, 3) İletişim çıktıları (E-posta/Jira).
- **Karar:** Analist; hızlı prototipleme kabiliyeti ve "Vibe Coding" uyumluluğu nedeniyle Streamlit kullanmaya karar verdi.

### 2. Aşama: Uygulama ve "Vibe Coding"
- **Analist:** 10 maddelik bir JSON kataloğu oluşturulmasını istedi. Bu ürünlerin en az %50'sinin "çevre dostu" (eco-friendly) olması, ancak bunun sadece ürün açıklamaları üzerinden anlaşılması gerektiğini belirtti.
- **AI:** catalog.json dosyasını oluşturdu. "Geri dönüştürülmüş plastik şişeler", "sürdürülebilir orman yönetimi" gibi nüanslı Türkçe açıklamalar kullandı.
- **Analist:** Streamlit uygulamasının "Premium" görünmesi; arama ve niyet okuma (intent) mantığının birbirinden net bir şekilde ayrılması talimatını verdi.
- **AI:** app.py dosyasını yazdı. Glassmorphism ve karanlık tema (dark theme) içeren özel bir CSS katmanı uyguladı. Çekirdek mantık olarak extract_intent fonksiyonunu ekledi.

### 3. Aşama: Hata Ayıklama (Debugging) ve İyileştirme
- **Sorun 1:** Standart arama mantığı "eco-intent" (çevre dostu niyeti) özelliğini gölgeliyordu.
- **Çözüm:** Eğer bir eco_intent algılanırsa, standart isim aramasını devre dışı bırakıp doğrudan ürün açıklamalarındaki anlamsal verilere odaklanan mantık rafine edildi.
- **Sorun 2 (Hatalı Pozitifler):** Test sırasında "sdfsdfeco" gibi anlamsız dizilerin, alt dize (substring) eşleşmesi nedeniyle çevre dostu niyetini tetiklediği fark edildi.
- **Çözüm:** Hem Niyet Çıkarımı (Intent Extraction) hem de Ürün Filtreleme katmanları, Regex Kelime Sınırları (\b) kullanacak şekilde güncellendi. Bu, yalnızca tam kelime eşleşmelerinin tanınmasını sağlayarak teknik hassasiyeti artırdı ve hatalı pozitifleri ortadan kaldırdı.
- **Analist Dokunuşu:** Kodun arkasındaki "Ürün Analisti" (Product Analyst) düşünce yapısını açıkça göstermek için uygulama içine bir "Analist Notu" (Analyst Note) eklendi.

### 4. Aşama: Hibrit Niyet Motoru (LLM Fallback)
- **Hedef:** "İyi" olanı "Net Üstün" seviyesine çıkarmak.
- **Analist:** "Keyword eşleştirme iyi ama LLM fallback ile bunu daha sağlam hale getirmeliyiz" dedi.
- **AI Uygulaması:**
    - Semantik sınıflandırma için `gpt-4o-mini` entegre edildi.
    - "Maliyet Odaklı" bir mimari kurgulandı: Keywords (Hızlı Yol) → LLM (Fallback).
    - API çağrılarını en aza indirmek ve gecikmeyi önlemek için `@st.cache_data` dekoratörü kullanıldı.
- **Karar:** Manuel bir "AI-Enhanced Search" (Yapay Zeka Destekli Arama) toggle'ı eklendi. Bu, "Feature Flag" (Özellik Bayrağı) mantığını ve A/B test imkanlarını göstermek için stratejik bir hamleydi.

### 5. Aşama: Üretim Hazırlığı ve Güvenlik
- **Analist:** API anahtarının güvenli olmasını, GitHub'a sızmamasını istedi.
- **AI Uygulaması:**
    - Yerel geliştirme için `.streamlit/secrets.toml` dosyası oluşturuldu.
    - Hassas verilerin sızmasını önlemek amacıyla güçlü bir `.gitignore` dosyası eklendi.

### 6. Aşama: Vizyonu Ölçeklendirme
- **Tartışma:** Anahtar kelimelerin ötesine nasıl geçilir?
- **AI Önerisi:** Vektör Gömme (Vector Embeddings) veya LLM tabanlı kategorizasyona geçiş.
- **Sonuç:** Statik kelime taramasından Vektör Veritabanları (Vector DB) ve Semantik Arama (Semantic Search) mimarisine geçiş planlandı. Bu vizyon, ürünün milyarlarca satırlık kataloğa ölçeklenmesi için teknik yol haritasına dahil edildi.
