import os
import streamlit as st
from groq import Groq

MODEL = "openai/gpt-oss-20b"

st.set_page_config(page_title="AI Content Assistant", page_icon="✍️")

st.title("✍️ AI Content Assistant")
st.write("Create ready-to-post content with Groq.")

content_type = st.selectbox("Content type", [
    "Social media post", "Educational post", "Promotional post",
    "Product announcement", "Personal brand post",
    "Storytelling post", "Short-form video script"
])

platform = st.selectbox("Platform", [
    "LinkedIn", "Instagram", "Facebook", "X (Twitter)", "TikTok"
])

topic = st.text_input("Topic", placeholder="e.g. Benefits of learning Python")
audience = st.text_input("Target audience", placeholder="e.g. University students")
tone = st.selectbox("Tone", [
    "Professional", "Friendly", "Educational",
    "Persuasive", "Inspirational", "Casual"
])

def get_api_key():
    try:
        key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        key = ""
    return key or os.getenv("GROQ_API_KEY", "")

def generate_content():
    api_key = get_api_key()
    if not api_key:
        st.error("GROQ_API_KEY was not found. Add it to Streamlit Secrets.")
        return
    if not topic.strip() or not audience.strip():
        st.warning("Please enter both a topic and target audience.")
        return

    client = Groq(api_key=api_key)

    prompt = f"""
Create a complete, ready-to-publish piece of content.

Content type: {content_type}
Platform: {platform}
Topic: {topic}
Target audience: {audience}
Tone: {tone}

Requirements:
- Make it suitable for the selected platform.
- Start with an engaging hook.
- Keep it natural and useful.
- Do not invent statistics, testimonials, facts, or experiences.
- Include a clear call to action where appropriate.
- Provide a separate short caption.
- Provide 5 to 10 relevant hashtags.
- Do not put hashtags inside the main post.
- For X (Twitter), keep the post concise.
- For a short-form video script, use Hook, Body, and CTA.

Return exactly:

POST:
[complete post or script]

CAPTION:
[short caption]

HASHTAGS:
[hashtags separated by spaces]
"""

    with st.spinner("Creating your content..."):
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional social media content writer."
                },
                {"role": "user", "content": prompt}
            ],
            temperature=0.8,
            max_completion_tokens=1500
        )

    return response.choices[0].message.content

if st.button("✨ Generate Content", type="primary", use_container_width=True):
    try:
        result = generate_content()
        if result:
            st.divider()
            st.subheader("Your Content")
            st.text_area("Generated content", value=result, height=500)
            st.download_button(
                "⬇️ Download content",
                data=result,
                file_name="generated_content.txt",
                mime="text/plain",
                use_container_width=True
            )
    except Exception as error:
        st.error(f"Something went wrong: {error}")

st.divider()
st.caption("Powered by Streamlit + Groq")
