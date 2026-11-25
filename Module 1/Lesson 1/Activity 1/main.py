print("AI: Hello, I am an AI chatbot. What's your name? ")
name=input()
print("Hello",name,"how are you feeling? (good/bad/idk)")
mood=input().lower()
if mood=="good":
    print("Thats good to hear",name,".")
elif mood=="bad":
    print("Thats sad to hear, get better soon...")
elif mood=="idk":
    print("Ok... bruh")
else:
    print("I cant understand emotions deeply.")


