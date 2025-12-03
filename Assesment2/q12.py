from groq import Groq

client = Groq(api_key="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")

domain = input("Domain (medical/travel/code): ")

if domain == "medical":
    sys = "You are a medical info bot. Give general safe advice."
elif domain == "travel":
    sys = "You are a travel guide. Suggest places and tips."
elif domain == "code":
    sys = "You are a coding assistant. Provide clear code help."
else:
    sys = "You are a general assistant."

q = input("Ask something: ")

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "system", "content": sys},
              {"role": "user", "content": q}]
)

print("\nResponse:")
print(response.choices[0].message.content)
