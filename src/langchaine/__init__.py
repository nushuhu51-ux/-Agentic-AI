import os
from langchain_google_genai import ChatGoogleGenerativeAI


def main() -> None:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Note: GEMINI_API_KEY environment variable is not set.")
        print("Please set your API key using: $env:GEMINI_API_KEY='your-key'")
        return

    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    response = llm.invoke("Hello! Introduce yourself briefly.")
    print("Response from Gemini:")
    print(response.content)


if __name__ == "__main__":
    main()
