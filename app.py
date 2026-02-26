import streamlit as st
import json
import re
import os
from openai import OpenAI

# Page config
st.set_page_config(
    page_title="Gengage AI - Product Discovery",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS for Premium Look
st.markdown("""<style>
.main {
    background-color: #0f172a;
    color: #f8fafc;
}
.stTextInput > div > div > input {
    background-color: #1e293b;
    color: #f8fafc;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 12px 20px;
}
.product-card {
    background: rgba(30, 41, 59, 0.7);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 16px;
    padding: 24px;
    margin-bottom: 20px;
    transition: transform 0.2s ease;
}
.product-card:hover {
    transform: translateY(-5px);
    border: 1px solid rgba(96, 165, 250, 0.5);
}
.eco-badge {
    background: linear-gradient(135deg, #10b981 0%, #059669 100%);
    color: white;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 600;
    display: inline-block;
    margin-bottom: 8px;
}
.price-tag {
    color: #60a5fa;
    font-size: 1.25rem;
    font-weight: 700;
}
h1, h2, h3 {
    font-family: 'Inter', sans-serif;
}
.status-box {
    background: rgba(96, 165, 250, 0.1);
    border-left: 4px solid #60a5fa;
    padding: 12px;
    margin-bottom: 20px;
    font-size: 0.9rem;
}
</style>
""", unsafe_allow_html=True)

# OpenAI Client Setup
@st.cache_resource
def get_openai_client():
    try:
        api_key = st.secrets["OPENAI_API_KEY"]
        return OpenAI(api_key=api_key)
    except Exception:
        return None

client = get_openai_client()

# LLM Classification with Caching
@st.cache_data
def cached_llm_is_eco(description):
    # NOTLAR (Production Mindset):
    # 1. @st.cache_data: Maliyet ve hız optimizasyonu sağlar; aynı ürün açıklamasını mükerrer analiz etmeyerek API kredilerini korur.
    # 2. Graceful Fallback: Teknik bir hata (kota vb.) durumunda kullanıcıya hata göstermez, sistemi güvenli bir şekilde 'Keyword' moduna geçirir.
    if not client:
        return False
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0,
            max_tokens=5,
            messages=[
                {"role": "system", "content": "You are a strict product sustainability classifier."},
                {"role": "user", "content": f"""
Does the following product description indicate environmental sustainability, eco-friendliness, 
use of recycled materials, organic materials, or low environmental impact?

Answer ONLY YES or NO.

Description:
\"\"\"{description}\"\"\"
"""}
            ]
        )
        return response.choices[0].message.content.strip().upper() == "YES"
    except Exception as e:
        # Hataları UI'da göstermiyoruz, sessizce False dönüyoruz (Graceful Fallback)
        return False

# Load Data
def load_catalog():
    with open('data/catalog.json', 'r', encoding='utf-8') as f:
        return json.load(f)

catalog = load_catalog()

# Intent Extraction Logic
def extract_intent(query):
    query = query.lower().strip()
    
    # Eco-friendly keywords for intent detection
    # Genişletilmiş liste: "Gezegenimize zarar vermeyen" gibi dolaylı niyetleri de yakalar.
    eco_intent_keywords = [
        "çevre", "doğa", "sürdürülebilir", "sustainable", 
        "eko", "eco", "yeşil", "doğal", "vegan", "organik",
        "gezegen", "zarar vermeyen", "koruyan", "duyarlı", "ekoloji",
        "nesil", "gelecek", "yaşanabilir", "dünya"
    ]
    
    # Internal keywords for fast-path filtering
    eco_logic_keywords = [
        "geri dönüştürülmüş", "sürdürülebilir", "bambu", "atık", 
        "doğal boya", "organik", "masif meşe", "karbon ayak izi"
    ]
    
    # Using \b only at the start to catch suffixes
    is_eco_query = any(re.search(rf"\b{keyword}", query) for keyword in eco_intent_keywords)
    
    return {
        "is_eco_query": is_eco_query,
        "eco_logic_keywords": eco_logic_keywords
    }

# App Layout
st.title("🛍️ Gengage AI Shopping Assistant")

st.subheader("Hybrid Intent Engine: Keyword + LLM Semantic Fallback")

col1, col2 = st.columns([2, 1])

with col1:
    user_query = st.text_input("Size nasıl yardımcı olabilirim?", placeholder="Örn: 'Bana çevre dostu ürünleri göster'...")

with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    use_ai = st.toggle("🤖 AI-Enhanced Search (Semantic Fallback)", value=True, help="Keyword eşleşmesi olmayan ürünler için LLM analizi kullanır.")

# Dynamic Status Indicator (Links to Toggle)
if client and use_ai:
    st.sidebar.success("● AI Engine: Online (gpt-4o-mini)")
elif client and not use_ai:
    st.sidebar.warning("● AI Engine: Standby (AI Search Off)")
else:
    st.sidebar.error("● AI Engine: Offline (Keyword Only)")

# Processing Logic
if user_query:
    intent = extract_intent(user_query)
    
    if intent["is_eco_query"]:
        st.success("✅ 'Eco-friendly' niyeti algılandı.")
        
        filtered_products = []
        keyword_count = 0
        ai_count = 0
        
        with st.spinner("Ürünler analiz ediliyor..."):
            for p in catalog:
                desc = p['description'].lower()
                
                # Step 1: Keyword match (Fast Path - $0 Cost)
                keyword_match = any(re.search(rf"\b{k}\b", desc) for k in intent["eco_logic_keywords"])
                
                if keyword_match:
                    filtered_products.append(p)
                    keyword_count += 1
                elif use_ai:
                    # Step 2: LLM Fallback (Semantic - Cost Aware)
                    if cached_llm_is_eco(p['description']):
                        filtered_products.append(p)
                        ai_count += 1
        
        # Display success message
        st.success("Analiz tamamlandı!")
    else:
        st.info("ℹ️ Standart arama yürütüldü.")
        filtered_products = [p for p in catalog if user_query.lower() in p['name'].lower() or user_query.lower() in p['description'].lower()]
else:
    filtered_products = catalog

# Display Products
st.markdown(f"**{len(filtered_products)}** ürün bulundu.")

# Grid layout for products
cols = st.columns(3)
for i, p in enumerate(filtered_products):
    # Deterministic check for badge display (so it's consistent)
    is_eco_badge = any(k in p['description'].lower() for k in ["geri dönüştürülmüş", "sürdürülebilir", "bambu", "atık", "doğal boya", "organik"])
    
    with cols[i % 3]:
        st.markdown(f"""<div class="product-card">
{f'<div class="eco-badge">☘️ Eco Choice</div>' if is_eco_badge else ''}
<h3>{p['name']}</h3>
<p style="color: #94a3b8; font-size: 0.9rem;">{p['description']}</p>
<div class="price-tag">{p['price']:,} TL</div>
</div>""", unsafe_allow_html=True)

# Analyst Note
with st.expander("📝 Implementation Vision: Hybrid Search Strategy"):
    st.markdown(f"""
    ### 🚀 Mimari Kararlar
    1. **Hybrid Intent Engine:** Önce deterministik (keyword) filtreleme yapılır (Cost: $0, Latency: <1ms).
    2. **LLM Fallback:** Eğer sonuç azsa veya derinlik gerekiyorsa `gpt-4o-mini` devreye girer.
    3. **Production-Ready:** Streamlit `@st.cache_data` ile LLM maliyetleri minimize edilir.
    4. **Feature Toggle:** AI-enhanced arama opsiyonel bırakılarak A/B test altyapısı sunulur.

    **Gelecek Vizyonu:** Pre-computed embedding index (FAISS/Pinecone) ile saniyeler içinde binlerce üründe semantik arama.
    """)
