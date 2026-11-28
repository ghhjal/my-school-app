import streamlit as st

NEW_URL = "https://zi-edu.onrender.com"

st.set_page_config(
    page_title="منصة زياد الذكية — الانتقال للإصدار الجديد",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    f"""<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@600;700;800;900&display=swap');
#MainMenu, footer, header, [data-testid="stToolbar"], [data-testid="stDecoration"] {{
  visibility: hidden !important;
  display: none !important;
}}
html, body, [data-testid="stAppViewContainer"], .stMarkdown, .stMarkdown * {{
  font-family: 'Cairo', sans-serif !important;
}}
html, body, [data-testid="stAppViewContainer"] {{
  background: radial-gradient(circle at top, #E0EEFC 0%, #F4F8FD 55%, #EEF4FB 100%) !important;
  direction: rtl;
}}
.redirect-card {{
  max-width: 500px;
  margin: 28px auto 0;
  background: #FFFFFF;
  border: 1px solid #D5E2F0;
  border-radius: 26px;
  overflow: hidden;
  box-shadow: 0 22px 48px -16px rgba(11, 31, 58, 0.18);
  text-align: center;
}}
.card-hero {{
  background: linear-gradient(135deg, #0B1F3A 0%, #0F3D75 58%, #0284C7 100%);
  padding: 26px 24px 24px;
}}
.hero-badge {{
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: rgba(255, 255, 255, 0.13);
  border: 1px solid rgba(254, 240, 138, 0.35);
  color: #FEF08A;
  padding: 5px 16px;
  border-radius: 999px;
  font-size: 13px;
  font-weight: 800;
  margin-bottom: 14px;
}}
.r-title {{
  margin: 0;
  font-size: 25px !important;
  font-weight: 900 !important;
  color: #FFFFFF !important;
  line-height: 1.5 !important;
}}
.r-title-highlight {{
  display: inline-block;
  margin-top: 6px;
  padding: 2px 14px;
  border-radius: 12px;
  background: rgba(254, 240, 138, 0.16);
  color: #FEF08A !important;
  font-size: 22px !important;
  font-weight: 900 !important;
}}
.card-body {{
  padding: 26px 24px 24px;
}}
.r-desc {{
  margin: 0 0 22px;
  font-size: 15px;
  font-weight: 700;
  color: #475569;
  line-height: 1.85;
}}
.go-btn {{
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  width: 100%;
  box-sizing: border-box;
  padding: 15px 22px;
  border-radius: 16px;
  border: none !important;
  outline: none !important;
  background: linear-gradient(135deg, #0F3D75 0%, #0284C7 100%);
  color: #FFFFFF !important;
  text-decoration: none !important;
  font-size: 17px;
  font-weight: 900;
  box-shadow: 0 12px 26px -8px rgba(2, 132, 199, 0.55);
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}}
.go-btn:hover, .go-btn:focus, .go-btn:active {{
  transform: translateY(-2px);
  box-shadow: 0 16px 30px -8px rgba(2, 132, 199, 0.65);
  border: none !important;
  outline: none !important;
  color: #FFFFFF !important;
}}
.hint-box {{
  margin-top: 18px;
  padding: 13px 16px;
  border-radius: 14px;
  background: #F8FAFC;
  border: 1px solid #E2E8F0;
  border-right: 4px solid #0284C7;
  font-size: 13.5px;
  font-weight: 700;
  color: #334155;
  line-height: 1.75;
  text-align: right;
}}
.url-pill {{
  display: inline-block;
  margin-top: 16px;
  padding: 5px 14px;
  border-radius: 999px;
  background: #F1F5F9;
  font-size: 13px;
  font-weight: 800;
  color: #475569;
  direction: ltr;
  user-select: all;
}}
.teacher-sig {{
  margin-top: 18px;
  padding-top: 14px;
  border-top: 1px solid #E2E8F0;
  font-size: 13.5px;
  font-weight: 800;
  color: #1E293B;
}}
</style>
<div class="redirect-card">
<div class="card-hero">
<div class="hero-badge">🎓 منصة زياد التعليمية الذكية</div>
<div class="r-title">تمت ترقية المنصة بنجاح<br><span class="r-title-highlight">مرحباً بكم في الإصدار الجديد</span></div>
</div>
<div class="card-body">
<p class="r-desc">انتقلنا إلى بوابة جديدة أسرع مع دعم إشعارات الجوال ورفع المشاريع.<br>اضغط على الزر أدناه للدخول إلى المنصة الجديدة مباشرة:</p>
<a class="go-btn" href="{NEW_URL}" target="_blank" rel="noopener noreferrer"><span>الانتقال إلى المنصة الجديدة الآن</span><span>←</span></a>
<div class="hint-box">💡 <strong>ملاحظة مهمة:</strong> نرجو حذف هذا الاختصار القديم من شاشة الجوال، ثم تثبيت الرابط الجديد وتفعيل الإشعارات.</div>
<div class="url-pill">{NEW_URL}</div>
<div class="teacher-sig">إشراف المعلم: أ. زياد المعمري</div>
</div>
</div>""",
    unsafe_allow_html=True,
)
