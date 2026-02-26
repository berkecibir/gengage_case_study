# 🛋️ Gengage AI Shopping Assistant: Hybrid Intent Engine

This repository contains a production-ready prototype developed for the **Gengage Technical Product Analyst Challenge**. 

The goal was to solve the "unstructured data" problem for a furniture retailer by enabling users to find "eco-friendly" products without pre-existing database tags.

## 🚀 Live Demo
🔗 **[Gengage AI Shopping Assistant Live Demo](https://gengage-case-study-berke-atahan.streamlit.app/)**

## 🧠 Core Features
- **Hybrid Intent Engine:** A two-tier filtering system.
    - **Fast Path (Keywords):** Instant, zero-cost filtering using optimized regex pattern matching.
    - **Semantic Fallback (LLM):** If keywords aren't enough, `gpt-4o-mini` analyzes product descriptions to understand the sustainability intent.
- **Cost-Aware Architecture:** Uses `@st.cache_data` and a "Keyword-First" approach to minimize API costs and latency.
- **AI-Enhanced Search Toggle:** A feature-flag mindset to give users control over AI features.
- **Turkish Language Support:** Advanced intent detection handling Turkish suffixes (e.g., "doğayı", "çevreci").

## 📈 Business Impact (Product Perspective)
- **Zero-Data Overhead:** Launch "Eco-friendly" filtering today without waiting months for manual data tagging.
- **Scalability:** The hybrid approach is designed to scale to millions of products by optimizing LLM usage only for edge cases.
- **Privacy & Security:** Built-in PII protection by analyzing only product descriptions, not user data.

## 🛠️ Tech Stack
- **Framework:** [Streamlit](https://streamlit.io/)
- **Intelligence:** [OpenAI API](https://openai.com/) (`gpt-4o-mini`)
- **Data:** JSON-based product catalog.

## 📁 Repository Structure
- `app.py`: Main application logic.
- `data/catalog.json`: Product database with unstructured descriptions.
- `ai_collaboration_log.md`: Detailed log of the Human-AI pair programming process.
- `deliverables/`: Client email and implementation vision documents.

## 🔐 Security Note
The OpenAI API key is handled via Streamlit's native secret management and is excluded from this repository for security.

---
*Developed by Berke Atahan during the Gengage Technical Product Analyst Challenge.*
