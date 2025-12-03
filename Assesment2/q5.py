from groq import Groq

client = Groq(api_key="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")  # put your correct key here

sys_prompt = """Be an interactive model. Chat with the user and clarify doubts.
When the user types 'exit', end the chat politely.Respond only in valid JSON with 
{
 "heading": "",
 "points": []
}

 """

while True:
    user_ip = input("What to ask something: ")

    if user_ip.lower() == "exit":
        print("system: Goodbye! Have a great day")
        break

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": sys_prompt},
            {"role": "user", "content": user_ip}
        ],
        temperature=2,
        max_tokens=1000,
        top_p=1,
        
    )

    print("\nsystem:")
    print(response.choices[0].message.content)
