from groq import Groq

client = Groq(api_key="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")


temp = float(input("Temperature (0-2): ") )
mod=input(" enter the model:(llama-3.3-70b-versatile/meta-llama/llama-4-maverick-17b-128e-instruct..)")
prompt = input("Enter your prompt: ")

response = client.chat.completions.create(
    model=mod,
    temperature=temp,
    max_tokens=500,
    messages=[{"role": "system", "content": "Act as a friendly model"},
              {"role":"user","content":prompt}]
)

print("\nResponse:")
print(response.choices[0].message.content)
