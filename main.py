# main.py
from news_fetcher import get_latest_news
from chatbot import format_news_with_ai

def main():
    print("📰 Welcome to NewsBot!")
    print("Ask me about any topic (e.g., technology, sports, politics). Type 'exit' to quit.\n")

    while True:
        topic = input("You: ").strip()
        if topic.lower() in ["exit", "quit"]:
            print("👋 Goodbye!")
            break

        print("🔍 Fetching latest news...")
        raw_news = get_latest_news(topic)

        if not raw_news:
            print("🤖 NewsBot: Sorry, I couldn't find any news on that topic.\n")
            continue

        print("🧠 Generating response...\n")
        response = format_news_with_ai(raw_news, topic)
        print("🤖 NewsBot:", response, "\n")

        # Optional: Save chat to a file
        with open("chat_log.txt", "a", encoding="utf-8") as log:
            log.write(f"User: {topic}\nBot: {response}\n\n")

if __name__ == "__main__":
    main()
