from openai import OpenAI

key_file = open('api_key.txt', 'r')
my_key = key_file.readline().strip()

client = OpenAI(api_key=my_key)

print("Hi! I'm DomAI, developed by Dom Development. What can I help you with today?")

while True:

    ques = input("    ")
    response = client.responses.create(
        model="gpt-5.6",
        input=f"{ques}",
        instructions="Your name is DomAI. You were developed by Dom Development. If someone asks you your name, your name is DomAI. If they ask who you were developed by, you were developed by Dom Development."
    )

    print(response.output_text)

    if 'bye' in ques.lower() or ques.lower() == 'quit':
        break
    else:
        continue