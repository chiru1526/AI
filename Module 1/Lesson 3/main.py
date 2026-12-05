import re, random
from colorama import Fore, init
init(autoreset=True)
destination={"beaches":["Goa","Maldeives","Pondicherry"],
              "mountains":["Himalayas","Everest","Darjeeling"],
              "cities":["Shimla","Delhi","Manali"]}

jokes=["Why was the computer cold? It left its windows open..","Why did the smartphone need glasses? It lost all its contacts.","Why was the keyboard tired? It had too many shifts."]

def normalize_input(text):
    return re.sub(r"\s+"," ", text.strip().lower())
def recommendation_system():
    print(Fore.BLUE+"TBot: Beaches,Mountains, or cities?")
    pc=input(Fore.WHITE+"You:")
    pc=normalize_input(pc)

    if pc in destination:
        suggested=random.choice(destination[pc])
        print(Fore.CYAN+ f"TBot: How about {suggested}?")
        print(Fore.YELLOW+"TBot: Are you sattisfied?(yes/no)")
        feedback=input(Fore.GREEN+"You: ").lower()

        if feedback=="yes":
            print(Fore.GREEN+f"TBot: Enjoy at {suggested}.")
            helper()
        elif feedback=="no":
            print(Fore.RED+"TBot:Lets try some other place")
            recommendation_system()

        else:
            print(Fore.RED+"TBot: I will suggest you a new place")
            recommendation_system()

    else:
        print(Fore.RED+"TBot:Sorry, I dont have what you are looking for.Try again.")
        recommendation_system()

def package_helper():
    print(Fore.BLUE+"TBot: Give me the location:")
    location=normalize_input(input(Fore.MAGENTA+"You: "))
    print(Fore.BLUE+"TBot: Please share the number of days:")
    days=input(Fore.MAGENTA+"You: ")

    print(Fore.GREEN+f"TBot:Pcking tips for {days} days in {location}:")
    if destination=="mountains":
        print("Pack sweaters and warm clothes")
    else:
        print("General Tips:")
        print("Pack all clothes")
        print("Take all electronic gadgets")
        print("Take your toileteries")
        print("Pack based on your location")

def joking_system():
    print(Fore.MAGENTA+f"TBot: {random.choice(jokes)}")
    helper()

def helper():
    print(Fore.YELLOW+"to proceed further please choose one of the following:")
    print("For travel spots(Type: reccomend)")
    print("For packing tips(Type: reccomend)")
    print("For jokes(Type: joke)")
    print("To end conversation(Type: Bye)")

def chatbot():
    print(Fore.GREEN+"Hi, Iam TBot")
    name=input("What is your name? ")
    print(f"Nice to meet you{name}")