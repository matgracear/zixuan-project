# app.py
import streamlit as st
from news_fetcher import get_latest_news
from chatbot import format_news_with_ai

st.set_page_config(page_title="NewsBot", page_icon="📰")

st.title("📰 AI NewsBot")
st.subheader("Get the latest headlines, summarized by AI")
st.markdown("Enter a topic like `technology`, `sports`, `health`, or anything you're curious about.")

topic = st.text_input("Topic", value="technology")

if st.button("Get News"):
    with st.spinner("Fetching news and summarizing..."):
        news = get_latest_news(topic)

        if not news:
            st.error("No news found or API error.")
        else:
            summary = format_news_with_ai(news, topic)
            st.success("Here's what I found:")
            st.write(summary)

            with st.expander("📰 See raw headlines"):
                st.text(news)

