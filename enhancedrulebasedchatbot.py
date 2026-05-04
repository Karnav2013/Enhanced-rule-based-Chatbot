import re
import random
from colorama import Fore, Style, init

init(autoreset=True)

destinations = {
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"]
}

jokes = [
    "Why don't programmers like nature? Too many bugs!",
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do travelers always feel warm? Because of all their hot spots!"
]

weather_data = {
    "tokyo": "Sunny, 28°C",
    "paris": "Cloudy, 20°C",
    "new york": "Rainy, 18°C"
}

city_times = {
    "tokyo": "10:30 PM",
    "paris": "3:30 PM",
    "new york": "9:30 AM"
}

news_updates = [
    "Flights are cheaper this week!",
    "New tourism spots opened in Bali.",
    "Heavy snowfall expected in mountain regions."
]

conversation_memory = []

def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def recommend():
    print(Fore.CYAN + "TravelBot: Beaches, mountains, or cities?")

    preference = input(Fore.YELLOW + "You: ")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])

        print(Fore.GREEN + f"TravelBot: How about {suggestion}?")

        print(Fore.CYAN + "TravelBot: Do you like it? (yes/no)")
        answer = normalize_input(input(Fore.YELLOW + "You: "))

        if answer == "yes":
            print(Fore.GREEN + f"TravelBot: Awesome! Enjoy {suggestion}!")

        elif answer == "no":
            print(Fore.RED + "TravelBot: Let's try another recommendation.")
            recommend()

        else:
            print(Fore.RED + "TravelBot: Please answer yes or no.")

    else:
        print(Fore.RED + "TravelBot: I don't have that category.")


def packing_tips():
    print(Fore.CYAN + "TravelBot: Where are you traveling?")
    location = normalize_input(input(Fore.YELLOW + "You: "))

    print(Fore.CYAN + "TravelBot: How many days?")
    days = input(Fore.YELLOW + "You: ")

    print(Fore.GREEN + f"\nPacking tips for {days} days in {location}:")

    print(Fore.GREEN + "- Pack versatile clothes.")
    print(Fore.GREEN + "- Bring chargers and adapters.")
    print(Fore.GREEN + "- Carry important documents.")
    print(Fore.GREEN + "- Check the weather forecast.")


def tell_joke():
    print(Fore.YELLOW + random.choice(jokes))

def weather_info():
    print(Fore.CYAN + "TravelBot: Which city?")
    city = normalize_input(input(Fore.YELLOW + "You: "))

    if city in weather_data:
        print(Fore.GREEN + f"Weather in {city.title()}: {weather_data[city]}")
    else:
        print(Fore.RED + "Sorry, weather data not available.")

def local_time():
    print(Fore.CYAN + "TravelBot: Which city?")
    city = normalize_input(input(Fore.YELLOW + "You: "))

    if city in city_times:
        print(Fore.GREEN + f"Local time in {city.title()}: {city_times[city]}")
    else:
        print(Fore.RED + "Sorry, time data not available.")

def news_update():
    print(Fore.MAGENTA + "Latest Travel News:")
    print(Fore.GREEN + random.choice(news_updates))

def save_memory(user_text):
    conversation_memory.append(user_text)

def show_memory():
    print(Fore.CYAN + "\nPrevious conversations:")

    if len(conversation_memory) == 0:
        print(Fore.RED + "No conversation history found.")

    else:
        for item in conversation_memory:
            print(Fore.GREEN + "- " + item)

def show_help():

    print(Fore.MAGENTA + "\n===== COMMANDS =====")

    print(Fore.GREEN + "recommendation  -> Travel suggestions")
    print(Fore.GREEN + "packing         -> Packing tips")
    print(Fore.GREEN + "joke            -> Funny jokes")
    print(Fore.GREEN + "weather         -> Weather information")
    print(Fore.GREEN + "time            -> Local city time")
    print(Fore.GREEN + "news            -> Travel news")
    print(Fore.GREEN + "memory          -> Show conversation history")

    print(Fore.CYAN + "Type 'exit' or 'bye' to quit.\n")


def future_nlp_note():
    print(Fore.BLUE + "\n[NLP NOTE]")
    print(Fore.WHITE + "Future NLP improvements could include:")
    print(Fore.WHITE + "- Understanding user emotions")
    print(Fore.WHITE + "- Smarter intent recognition")
    print(Fore.WHITE + "- AI-generated responses")
    print(Fore.WHITE + "- Speech recognition support\n")

def chatbot():

    print(Fore.CYAN + Style.BRIGHT + "Hello! I'm Enhanced TravelBot AI")

    name = input(Fore.YELLOW + "Your name: ")

    print(Fore.GREEN + f"Nice to meet you, {name}!")

    show_help()

    future_nlp_note()

    while True:

        user_input = input(Fore.YELLOW + f"{name}: ")

        user_input = normalize_input(user_input)

        save_memory(user_input)


        if re.search(r"recommend|suggest|travel", user_input):
            recommend()

        elif re.search(r"pack|packing", user_input):
            packing_tips()

        elif re.search(r"joke|funny|laugh", user_input):
            tell_joke()

        elif re.search(r"weather|temperature|forecast", user_input):
            weather_info()

        elif re.search(r"time|clock", user_input):
            local_time()

        elif re.search(r"news|update", user_input):
            news_update()

        elif re.search(r"memory|history", user_input):
            show_memory()

        elif re.search(r"help|commands", user_input):
            show_help()

        elif re.search(r"exit|bye|quit", user_input):
            print(Fore.CYAN + "TravelBot: Goodbye and safe travels!")
            break

        else:
            print(Fore.RED + "TravelBot: Sorry, I didn't understand that.")

if __name__ == "__main__":
    chatbot()