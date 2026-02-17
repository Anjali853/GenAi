from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
model=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", 
    temperature=0.9,
    max_tokens=None,
    max_retries =2,
)
role = input("what role you want to given to llm")

history=[SystemMessage(content=role)]
print("Let's resolve your queries \n")
while True:
    text=input("User :")
    history.append(HumanMessage(content=text))
    result =model.invoke(history)
    history.append(AIMessage(content=result.content))
    print("BOT :",result.content,"\n\n")
    if text=="quit":
        break
