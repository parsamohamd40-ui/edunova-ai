import streamlit as st
import os
import base64
from groq import Groq
import pdfplumber

# ڕێکخستنی شاشەی مۆبایل
st.set_page_config(page_title="EduNova AI", page_icon="🎓", layout="centered")

# کلیلەکەت لێرە دابنێ
client = Groq(api_key="لێرە_کلیلەکەت_دابنێ")

# دیزاینی ڕووکارەکە بە CSS
st.markdown("""
    <style>
    .main { background-color: #0f172a; color: white; }
    .stButton>button { width: 100%; border-radius: 20px; height: 3em; background-color: #10b981; color: white; }
    .stTextInput>div>div>input { border-radius: 20px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🎓 EduNova AI")
st.write("یاریدەدەری زیرەکی پارسا بۆ زانستی پۆلی 9")

# بەشی هەڵبژاردنی پۆل و مۆد
with st.sidebar:
    st.header("ڕێکخستنەکان")
    grade = st.selectbox("پۆل هەڵبژێرە", ["9", "10", "11", "12"])
    mode = st.radio("مۆد هەڵبژێرە", ["Explain (ڕوونکردنەوە)", "Quiz (تاقیکردنەوە)", "Ask (پرسیار)"])
    
# بەشی بارکردنی وێنە (بۆ مۆبایل کامێرا دەکرێتەوە)
uploaded_image = st.file_uploader("وێنەی لاپەڕەکە بگرە یان باربکە", type=['jpg', 'png', 'jpeg'])

if uploaded_image:
    st.image(uploaded_image, caption="وێنەکە بارکرا", use_container_width=True)

question = st.text_input("پرسیارەکەت لێرە بنووسە...")

if st.button("ناردن و وەڵامدانەوە"):
    if question or uploaded_image:
        with st.spinner("EduNova خەریکی بیرکردنەوەیە..."):
            try:
                messages = [
                    {"role": "system", "content": "تۆ مامۆستایەکی پسپۆڕی زانستی. وەڵامەکان بە کوردی سۆرانی بنووسە."}
                ]
                
                user_content = [{"type": "text", "text": question if question else "ئەم وێنەیەم بۆ ڕوون بکەرەوە"}]
                
                if uploaded_image:
                    encoded_image = base64.b64encode(uploaded_image.read()).decode()
                    user_content.append({
                        "type": "image_url",
                        "image_url": {"url": f"data:image/jpeg;base64,{encoded_image}"}
                    })
                
                messages.append({"role": "user", "content": user_content})
                
                # بەکارهێنانی مۆدێلی جێگیری وێنە
                response = client.chat.completions.create(
                    model="llama-3.2-11b-vision-instant",
                    messages=messages,
                    temperature=0.3
                )
                
                st.success("وەڵامی EduNova:")
                st.write(response.choices[0].message.content)
                
            except Exception as e:
                st.error(f"هەڵەیەک ڕوویدا: {e}")
    else:
        st.warning("تکایە پرسیارێک بنووسە یان وێنەیەک دابنێ.")