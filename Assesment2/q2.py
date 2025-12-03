from groq import Groq

client = Groq(api_key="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")
with open("new.txt","r") as f:
    context=f.read()
    print(context)
sys_prompt=context
user_prompt=input("give topic and its role:")
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role":"system","content":sys_prompt},
            
            {"role": "user", "content":user_prompt}
    ]
)

print("\nExplanation:")
print(response.choices[0].message.content)

