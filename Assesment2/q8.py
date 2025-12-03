from groq import Groq

client = Groq(api_key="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")

sys_prompt="chat with the user be an interactive model "

variable= []

for i in range(1,4):
    
    user_prompt=input("hii lets chat:")
    
    variable.append(user_prompt)
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role":"system","content":f'{variable}'},
              {"role": "user", "content":user_prompt}
         ]
        

    )
    variable.append(response)
    print("\nresponse:")
    print(response.choices[0].message.content)
print(variable)

