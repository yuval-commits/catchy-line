import streamlit as st
import google.generativeai as genai

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="Catchy Headline Generator",
    page_icon="🔥",
    layout="wide"
)

# ----------------------------
# LOAD GEMINI
# ----------------------------
try:
    GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
except:
    st.error("Add GEMINI_API_KEY in Streamlit Cloud → Settings → Secrets")
    st.stop()

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("models/gemini-2.5-flash")

# ----------------------------
# HEADER
# ----------------------------
st.title("🔥 Catchy Headline Generator")
st.markdown("Generate click-worthy headlines for YouTube, Blogs, and Social Media.")

# ----------------------------
# INPUT SECTION
# ----------------------------
col1, col2 = st.columns([1, 1.4])

with col1:
    topic = st.text_input("Enter Topic", placeholder="e.g., Exercise")

    platform = st.selectbox(
        "Platform",
        ["YouTube", "Blog", "LinkedIn", "Instagram", "Twitter/X"]
    )

    tone = st.selectbox(
        "Tone",
        ["Bold", "Curious", "Emotional", "Educational", "Controversial", "Inspirational"]
    )

    audience = st.text_input("Target Audience", placeholder="e.g., Beginners, Entrepreneurs")

    seo_keyword = st.text_input("SEO Keyword (Optional)")

    num_titles = st.slider("Number of Titles", 5, 20, 10)

    clickbait_level = st.slider("Clickbait Intensity", 1, 10, 5)

    generate_btn = st.button("🚀 Generate Headlines")

# ----------------------------
# GENERATION
# ----------------------------
if generate_btn:

    if not topic:
        st.warning("Please enter a topic.")
        st.stop()

    with st.spinner("Crafting high-converting headlines..."):

        prompt = f"""
You are a viral content strategist.

Generate {num_titles} high-converting headlines.

Topic: {topic}
Platform: {platform}
Tone: {tone}
Target Audience: {audience}
SEO Keyword: {seo_keyword}
Clickbait Intensity (1-10): {clickbait_level}

After generating titles, also provide:

HEADLINE PERFORMANCE SCORE:
(Give each title a score out of 100)

POWER WORD ANALYSIS:
(Highlight emotionally strong words used)

Structure like this:

HEADLINES:
1.
2.
...

HEADLINE PERFORMANCE SCORE:

POWER WORD ANALYSIS:
"""

        response = model.generate_content(prompt)
        result = response.text

    with col2:
        st.subheader("📢 Generated Headlines")
        st.markdown(result)

        st.download_button(
            label="⬇ Download Headlines",
            data=result,
            file_name="headline_generator_output.txt",
            mime="text/plain"
        )

        if st.button("🔄 Regenerate"):
            st.rerun()