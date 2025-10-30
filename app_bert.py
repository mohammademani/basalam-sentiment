# app_bert.py
import streamlit as st
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
import torch
import re
from hazm import Normalizer, word_tokenize, stopwords_list


MODEL_DIR = r"H:\Deep_Learning\Streamlit\mystr\bert-fa-sentiment-best"   # ← پوشه‌ی مدل شما
normalizer = Normalizer()
stop_words = set(stopwords_list())


def clean_text(text: str) -> str:
    text = normalizer.normalize(text)
    text = re.sub(r"[^\w\s]", "", text)
    text = re.sub(r"\d+", "", text)
    tokens = [w for w in word_tokenize(text) if w not in stop_words]
    return " ".join(tokens)


@st.cache_resource
def load_model():
    return pipeline(
        "sentiment-analysis",
        model=MODEL_DIR,
        tokenizer=MODEL_DIR,
        device=-1          
    )

clf = load_model()


st.set_page_config(page_title="برچسب‌زن احساسات - BERT", page_icon=":)")
st.title("تشخیص احساسات فارسی (BERT)")

txt = st.text_area("متن خود را وارد کنید:", placeholder="مثلاً: این محصول واقعاً بد بود")
if st.button("تحلیل"):
    if txt.strip():
        with st.spinner("در حال تحلیل..."):
            cleaned = clean_text(txt)          
            result = clf([cleaned])[0]        
        label, score = result["label"], result["score"]
        st.success(f"احساس: **{label}**  (اطمینان: {score:.2%})")
        st.info(f"متن تمیز‌شده: {cleaned}")
    else:
        st.warning("لطفاً متنی وارد کنید.")