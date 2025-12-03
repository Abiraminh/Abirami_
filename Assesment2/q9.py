from groq import Groq
client=Groq(api_key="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")
sys_prompt="""Debug the code , find error and return improved version. 
 → Groq finds errors
 → returns improved version.
Format the above response in a formatted JSON with error list and improved code version in a JSON block. 

"""
with open("pyfile.py","r") as f:
    content=f.read()
    print(content)
user_prompt=content
response=client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role":"system","content":sys_prompt},
        {"role":"user","content":user_prompt}
    ]
)
print("\n Response:")
print(response.choices[0].message.content)
