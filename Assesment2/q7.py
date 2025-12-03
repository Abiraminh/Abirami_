from groq import Groq

client = Groq(api_key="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") 
lang = input("Choose Language (Tamil, Hindi, Malayalam):")
if lang.lower() == "tamil":
    system_prompt = "Translate the sentence in tamil language"
elif lang.lower() == "malayalam":
    system_prompt = "Translate the sentence in malayalam language"
elif lang.lower() == "hindi":
    system_prompt = "Translate the sentence in hindi language"
else:
    ("Translate not possible")

ip = input("Enter your sentence: ")

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": ip},
    ]
)

print("\nResponse:")
print(response.choices[0].message.content)
