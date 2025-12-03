from groq import Groq

client = Groq(api_key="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")

sys_prompt = "Chat with the user. Be an interactive model."
conversation = [] 

for i in range(1,4):

    user_prompt = input("You: ")
    conversation.append({"role": "user", "content": user_prompt})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "system", "content": sys_prompt}] + conversation  
              )

    reply = response.choices[0].message.content
    print("Assistant:", reply)

    conversation.append({"role": "assistant", "content": reply}) 
print(conversation)