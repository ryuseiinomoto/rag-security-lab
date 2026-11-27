from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()
response = client.responses.create(
    model="gpt-5.4-nano",
    input="先週注文したシャツがまだ届きません。いつ届きますか？"
)
print(response.output_text)
