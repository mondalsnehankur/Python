import streamlit as st
from database import init_db
from dashboard import show_dashboard
from learning import show_learning
from quizzes import show_quizzes
from analytics import show_analytics
from playground import show_playground
from goals import show_goals

st.set_page_config(page_title="ML Learning Hub", page_icon="🧠", layout="wide", initial_sidebar_state="expanded")
init_db()

# Shared visual system: warm canvas, deep navy navigation, soft cards and one clear accent.
st.markdown("""
<style>
:root{--ink:#202b3c;--muted:#788397;--accent:#e69a36;--accent-soft:#fff1d8;--line:#e9edf2;--canvas:#f6f7fb;--navy:#17243a}
.stApp{background:var(--canvas)}
[data-testid="stAppViewContainer"]{background:var(--canvas)}
.block-container{max-width:1500px;padding:1.5rem 2.3rem 3rem}
#MainMenu,footer{visibility:hidden}
header[data-testid="stHeader"]{background:transparent}
[data-testid="stSidebar"]{background:var(--navy);border-right:0}
[data-testid="stSidebar"]>div{padding-top:1.3rem}
[data-testid="stSidebar"] *{color:#eaf0f8}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p{color:#aebbd0}
[data-testid="stSidebar"] [data-testid="stRadio"]>div{gap:.38rem}
[data-testid="stSidebar"] [data-testid="stRadio"] label{padding:.72rem .85rem;border-radius:11px;border:1px solid transparent;background:transparent;transition:all .15s}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover{background:#263650}
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked){background:#31435f;border-color:#526784}
[data-testid="stSidebar"] [data-testid="stRadio"] label p{font-weight:600;font-size:.92rem}
[data-testid="stMetric"]{background:#fff;border:1px solid var(--line);border-radius:16px;padding:17px 18px;box-shadow:0 3px 14px rgba(28,43,67,.035)}
[data-testid="stMetricLabel"]{color:#788397;font-size:.82rem;font-weight:600}
[data-testid="stMetricValue"]{color:var(--ink);font-weight:750}
[data-testid="stMetricDelta"]{font-size:.78rem}
.stButton>button,.stFormSubmitButton>button{border-radius:11px;min-height:2.65rem;font-weight:650;border:1px solid #e3e7ee;transition:all .15s}
.stButton>button[kind="primary"],.stFormSubmitButton>button[kind="primary"]{background:#e69a36;border-color:#e69a36;color:#fff}
.stButton>button:hover{border-color:#d9912f;color:#b87319}
[data-testid="stVerticalBlockBorderWrapper"]{background:#fff;border:1px solid var(--line);border-radius:17px;box-shadow:0 4px 18px rgba(28,43,67,.035)}
[data-testid="stExpander"]{background:#fff;border:1px solid var(--line);border-radius:13px;overflow:hidden}
.stTextInput input,.stSelectbox div[data-baseweb="select"],.stNumberInput input{border-radius:10px}
h1,h2,h3{color:var(--ink);letter-spacing:-.025em}
h1{font-size:2rem!important;font-weight:780!important}
h2{font-size:1.35rem!important;font-weight:740!important}
h3{font-size:1.05rem!important;font-weight:700!important}
p,li{color:#536176}
[data-testid="stCaptionContainer"]{color:var(--muted)}
hr{border-color:var(--line)}
.hero-panel{background:linear-gradient(112deg,#192943 0%,#2b4564 62%,#4d667a 100%);border-radius:22px;padding:28px 32px;color:#fff;margin:4px 0 22px;position:relative;overflow:hidden}
.hero-panel:after{content:'✦';position:absolute;right:42px;top:0px;font-size:130px;color:rgba(255,255,255,.07)}
.hero-panel h1{color:#fff!important;font-size:2rem!important;margin:0 0 8px!important}
.hero-panel p{color:#e0e8f2!important;margin:0;max-width:650px;font-size:1rem}
.eyebrow{font-size:.72rem;text-transform:uppercase;letter-spacing:.13em;font-weight:800;color:#f3bd6d;margin-bottom:10px}
.section-kicker{font-size:.74rem;text-transform:uppercase;letter-spacing:.12em;color:#9aa5b5;font-weight:800;margin-bottom:5px}
.soft-note{background:#fff8eb;border:1px solid #f5e4c4;border-radius:13px;padding:13px 16px;color:#74552a}
.tag{display:inline-block;padding:5px 10px;border-radius:999px;background:#fff1d8;color:#98601d;font-size:.75rem;font-weight:700}
@media(max-width:900px){.block-container{padding:1rem 1rem 2rem}.hero-panel{padding:23px}.hero-panel h1{font-size:1.6rem!important}}
</style>
""", unsafe_allow_html=True)

pages = ["🏠  Overview", "📚  Learning centre", "📝  Quizzes", "🧪  ML laboratory", "📊  Analytics", "🏆  Goals"]
with st.sidebar:
    st.markdown("<div style='padding:4px 8px 22px'><div style='font-size:2rem'>🧠</div><div style='font-size:1.2rem;font-weight:800;color:white;letter-spacing:-.03em'>ML Learning Hub</div><div style='font-size:.76rem;color:#aebbd0;margin-top:4px'>Learn · Experiment · Improve</div></div>", unsafe_allow_html=True)
    st.markdown("<div style='font-size:.68rem;letter-spacing:.14em;color:#8292aa;font-weight:800;padding:0 10px 8px'>WORKSPACE</div>", unsafe_allow_html=True)
    selected = st.radio("Navigation", pages, label_visibility="collapsed", key="main_navigation")
    st.markdown("<div style='height:1px;background:#35445b;margin:22px 6px 16px'></div><div style='padding:0 10px;color:#aebbd0;font-size:.76rem;line-height:1.6'>Your personal space to build practical machine-learning skills, one concept at a time.</div>", unsafe_allow_html=True)

page_title = selected.split("  ",1)[-1]
head_left, head_right = st.columns([5,1])
with head_left:
    st.markdown(f"<div style='font-size:.75rem;color:#98a2b2;font-weight:700;letter-spacing:.1em;text-transform:uppercase'>LEARNING WORKSPACE</div><div style='font-size:1.55rem;color:#202b3c;font-weight:800;letter-spacing:-.04em'>{page_title}</div>", unsafe_allow_html=True)
with head_right:
    st.markdown("<div style='text-align:right;padding-top:12px'><span class='tag'>●  Personal workspace</span></div>", unsafe_allow_html=True)
st.markdown("<div style='height:1px;background:#e7ebf1;margin:16px 0 22px'></div>", unsafe_allow_html=True)

if selected == pages[0]: show_dashboard()
elif selected == pages[1]: show_learning()
elif selected == pages[2]: show_quizzes()
elif selected == pages[3]: show_playground()
elif selected == pages[4]: show_analytics()
else: show_goals()

st.markdown("<div style='border-top:1px solid #e7ebf1;margin-top:34px;padding-top:14px;color:#9aa3b1;font-size:.75rem'>ML Learning Hub <span style='float:right'>Learn at your own pace · Progress saved locally</span></div>", unsafe_allow_html=True)
