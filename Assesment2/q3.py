from groq import Groq

client = Groq(api_key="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") 
sys_prompt="""
Be an interactive model and clarify the doubt in a simple way
"""
prompts = [
   "computer",
   "system",
   "integer",
   "boolean",
   "list"
]

for prompt in prompts:
    print(f"\n=== Response for Prompt  ===")
    print("Prompt:", prompt)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role":"system","content":sys_prompt},
                  {"role": "user", "content": prompt}]
    )

    print("Response:")
    print(response.choices[0].message.content) 
