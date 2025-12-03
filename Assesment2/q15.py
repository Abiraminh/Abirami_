from groq import Groq
client=Groq(api_key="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")
sys_prompt="""Classify the sentence as Positive, negative and netural
example1:I'm happy
Ans:"positive sentence"
example2:I'm sad
Ans:"negative sentence"
"""
user_input=input("Enter a sentence:")
response = client.chat.completions.create(
    model="meta-llama/llama-4-maverick-17b-128e-instruct",
    messages=[
        {"role":"system","content":sys_prompt},
        {"role":"user","content":user_input}
    ]
)
print(response.choices[0].message.content)