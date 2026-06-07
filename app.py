import streamlit as st
import anthropic

st.set_page_config(
    page_title="Fiverr Gig Optimizer",
    page_icon="🚀",
    layout="centered",
    initial_sidebar_state="collapsed",
)

ANTHROPIC_API_KEY = st.secrets.get("ANTHROPIC_API_KEY", "")

SYSTEM_PROMPT = """You are a Fiverr SEO expert who has helped hundreds of freelancers get to the first page of search results. You know exactly what titles, tags, and descriptions rank — and what clients click on.

When given a gig's current details, you output:

1. OPTIMIZED TITLE (max 80 chars)
   - Start with a strong action verb
   - Include the top search keyword naturally
   - Be specific, not generic

2. 5 TAGS (each max 20 chars, comma separated)
   - Mix broad and niche keywords
   - Think like a buyer searching for this service

3. OPTIMIZED DESCRIPTION (300-400 words)
   - Open with the client's problem/goal (not "Hi, I'm...")
   - Use bullet points for deliverables
   - Include specific outcomes and turnaround time
   - End with a clear CTA

4. WHY THESE CHANGES WORK
   - 3-4 bullet points explaining the SEO and conversion logic

Format clearly with headers."""

def optimize_gig(title, category, description, target_client):
    client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
    prompt = f"""Optimize this Fiverr gig:

CURRENT TITLE: {title}
CATEGORY: {category}
TARGET CLIENT: {target_client}
CURRENT DESCRIPTION:
{description}

Provide the full optimization."""

    with st.spinner("Optimizing your gig..."):
        message = client.messages.create(
            model="claude-haiku-4-5",
            max_tokens=1500,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt}]
        )
    return message.content[0].text

# ── UI ──
st.title("🚀 Fiverr Gig Optimizer")
st.caption("Get more impressions, clicks, and orders — starting today.")
st.divider()

st.subheader("Your Current Gig Details")

title = st.text_input("Current Gig Title *", placeholder="e.g. I will write a blog post for your website")
category = st.text_input("Category / Subcategory *", placeholder="e.g. Writing & Translation > Blog Posts")
target_client = st.text_input("Who is your ideal client?", placeholder="e.g. SaaS startups, e-commerce stores, marketing agencies")
description = st.text_area("Current Gig Description *", placeholder="Paste your current description here...", height=200)

optimize_btn = st.button("Optimize My Gig 🚀", type="primary", use_container_width=True)

if optimize_btn:
    if not title.strip() or not description.strip():
        st.warning("Please fill in the required fields.")
    elif not ANTHROPIC_API_KEY:
        st.error("API key not configured.")
    else:
        result = optimize_gig(title, category, description, target_client)
        st.divider()
        st.subheader("Your Optimized Gig")
        st.markdown(result)
        st.download_button(
            "Download Optimization (.txt)",
            data=result,
            file_name="gig_optimization.txt",
            mime="text/plain",
        )

st.divider()
st.caption("Also try: [Freelance Proposal Generator](https://jpthemoney.gumroad.com/l/ytwapg) — Win more Upwork & Fiverr proposals. $19 one-time.")
