from groq import Groq

client = Groq(api_key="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")

system_prompt="""Explain the topic given by the user"""
user=input("enter the topic:")
 
response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role":"system","content":system_prompt},
            {"role": "user", "content":user}
        ]
    )

print("\nExplanation:")
print(response.choices[0].message.content)
