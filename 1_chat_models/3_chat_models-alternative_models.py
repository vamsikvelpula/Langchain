import os

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage

#LangChain's Chat Models Docs
# https://python.langchain.com/docs/integrations/chat/

# Setup environment variables and messages
load_dotenv()

messages = [
    SystemMessage(content="Solve the following math problems"),
    HumanMessage(content="What is the square root of 490?"),
]

# ---- LangChain OpenAI Chat Model Example ----

if os.getenv("OPENAI_API_KEY"):
    # Create a ChatOpenAI model
    model = ChatOpenAI(model="gpt-4o")

    # Invoke the model with messages
    result = model.invoke(messages)
    print(f"Answer from OpenAI: {result.content}")
else:
    print("Skipping OpenAI (missing OPENAI_API_KEY)")


# ---- Google Chat Model Example ----

if os.getenv("GOOGLE_API_KEY"):
    # https://console.cloud.google.com/gen-app-builder/engines
    # https://ai.google.dev/gemini-api/docs/models/gemini
    model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

    try:
        result = model.invoke(messages)
        print(f"Answer from Google: {result.content}")
    except Exception as e:
        print(f"Google request failed: {e}")
else:
    print("Skipping Google (missing GOOGLE_API_KEY)")
