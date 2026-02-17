from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
model=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.9,
    max_token=None,
    max_retries=2,
)
history=[]
print("Let's resolve your queries \n")
while True:
    text=input("User :")
    history.append(text)
    if text=="quit":
        break
    result=model.invoke(history)
    history.append(result.content)
    print("BOT :",result.content,"\n\n")

