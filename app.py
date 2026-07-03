import streamlit as st
from recommendation import recommend_movies

st.set_page_config(page_title="🎬 AI Movie Recommendation System", page_icon="🎬", layout="wide")

st.markdown("""
<style>
.stApp{
background:linear-gradient(135deg,#0F172A,#1E293B,#312E81);
background-attachment:fixed;
}
#MainMenu,header,footer{visibility:hidden;}
.main-box{
background:rgba(255,255,255,0.08);
backdrop-filter:blur(12px);
padding:40px;border-radius:22px;
box-shadow:0 8px 30px rgba(0,0,0,.5);
margin-top:15px;
}
.title{text-align:center;font-size:80px;font-weight:900;color:#FFD700;}
.subtitle{text-align:center;font-size:34px;color:#F8FAFC;margin:15px 0 20px;}
label{font-size:28px!important;font-weight:bold!important;color:white!important;}
div[data-baseweb="select"]{font-size:24px!important;}
.stButton>button{
width:100%;height:75px;font-size:30px;font-weight:bold;
background:linear-gradient(90deg,#FF512F,#DD2476);
color:white;border:none;border-radius:15px;
}
.movie-card{
background:rgba(255,255,255,.08);
backdrop-filter:blur(12px);
padding:28px;border-radius:18px;
margin-top:25px;border-left:8px solid #FFD700;
box-shadow:0 8px 25px rgba(0,0,0,.4);
}
.movie-title{font-size:38px;font-weight:bold;color:#FFD700;}
.movie-info{font-size:24px;line-height:2.1;color:white;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-box">
<div class="title">🎬 AI MOVIE RECOMMENDATION SYSTEM 🍿</div>
<div class="subtitle">✨ Discover Amazing Movies Based on Your Interests ✨</div>
</div>
""", unsafe_allow_html=True)

language = st.selectbox("🌍 Select Movie Language",
["Hindi 🇮🇳","English 🇺🇸","Gujarati 🪔"])
lang = {"Hindi 🇮🇳":"Hindi","English 🇺🇸":"English","Gujarati 🪔":"Gujarati"}[language]

genre_choice = st.selectbox("🎭 Select Movie Genre",
["Action 💥","Comedy 😂","Drama 🎭","Romance ❤️","Horror 👻","Thriller 🔥","Sci-Fi 🚀","Adventure 🏔️"])
genre = genre_choice.split()[0]

if st.button("🍿 Recommend Movies"):
    movies = recommend_movies(lang, genre)
    st.success("🎉 Here are your personalized movie recommendations!")
    st.balloons()
    for _, row in movies.iterrows():
        st.markdown(f"""
<div class="movie-card">
<div class="movie-title">🎥 {row['Movie']}</div>
<div class="movie-info">
🌍 <b>Language:</b> {row['Language']}<br>
🎭 <b>Genre:</b> {row['Genre']}<br>
📅 <b>Release Year:</b> {row['Year']}<br>
⭐ <b>IMDb Rating:</b> {row['Rating']}
</div>
</div>
""", unsafe_allow_html=True)
