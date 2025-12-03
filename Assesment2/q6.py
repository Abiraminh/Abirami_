from groq import Groq
client = Groq(api_key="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")
sys_prompt="""
summarize the given content by the user for half of the length
"""
count=0
user=input("Enter the text:")
count=len(user)
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role":"system","content":sys_prompt},
        {"role": "user", "content": user}
    ]
)
print("length of user input:",count)
print("\nExplanation:")
print(response.choices[0].message.content)
