import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    print("API KEY NOT FOUND IN .ENV")
    exit(1)

genai.configure(api_key=GEMINI_API_KEY)
genai_model = genai.GenerativeModel('gemini-pro')
prompt = "A startup in India is asking for funding of $25000. It is in a top tier city. Our machine learning model predicts this as 'High Value Funding' with probabilities 30% low value and 70% high value. Give a very short 2-sentence encouraging insight or strategic advice to an investor."

try:
    response = genai_model.generate_content(prompt)
    print("SUCCESS!")
    print(response.text)
except Exception as e:
    import traceback
    traceback.print_exc()
