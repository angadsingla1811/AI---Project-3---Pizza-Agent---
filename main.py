import random
from colorama import Fore, init

init(autoreset=True)

pizza_types = {
    "vegetarian": ["Margherita", "Farmhouse", "Veggie Supreme", "Cheese Pizza"],
    "non-vegetarian": ["Chicken Pepperoni", "Chicken BBQ", "Chicken Supreme"],
    "cheesy": ["Four Cheese", "Cheese Burst", "Extra Cheese"],
    "spicy": ["Spicy Paneer", "Jalapeno Special", "Spicy Chicken"]
}

jokes = [
    "Why did the pizza maker go to the doctor? Because he felt saucy!",
    "What did the pizza say to the topping? You complete me!",
    "Why was the pizza so good at telling jokes? It had great crust!",
    "What is a pizza's favorite song? Slice, Slice Baby!"
]

def show_help():
    print(Fore.CYAN + "\n🍕 PIZZA AGENT HELP 🍕")
    print(Fore.YELLOW + "You can ask me:")
    print(Fore.GREEN + "• Recommend a pizza")
    print(Fore.GREEN + "• Tell me a pizza joke")
    print(Fore.GREEN + "• Suggest toppings")
    print(Fore.GREEN + "• Give me a pizza quiz")
    print(Fore.GREEN + "• Tell me about pizza")
    print(Fore.GREEN + "• Exit the agent")

def pizza_joke():
    joke = random.choice(jokes)
    print(Fore.MAGENTA + "😂 " + joke)

def suggest_toppings():
    toppings = [
        "Cheese 🧀",
        "Mushrooms 🍄",
        "Olives 🫒",
        "Corn 🌽",
        "Capsicum 🫑",
        "Jalapenos 🌶️",
        "Paneer 🧀",
        "Chicken 🍗"
    ]

    print(Fore.CYAN + "\n🍕 Here are some yummy toppings:")
    for topping in toppings:
        print(Fore.GREEN + "• " + topping)

def recommend_pizza():
    print(Fore.CYAN + "\nWhat kind of pizza do you like?")
    print(Fore.YELLOW + "Choose: vegetarian, non-vegetarian, cheesy, or spicy")

    user_input = input(Fore.YELLOW + "You: ")
    user_input = user_input.lower()

    if user_input in pizza_types:
        pizza = random.choice(pizza_types[user_input])

        print(Fore.GREEN + f"🍕 I recommend {pizza}!")
        answer = input(
            Fore.YELLOW + "Would you like another pizza recommendation? (yes/no) "
        )
        answer = answer.lower()

        if answer == "yes":
            pizza = random.choice(pizza_types[user_input])
            print(Fore.GREEN + f"Try {pizza}! 😋")
        elif answer == "no":
            print(Fore.MAGENTA + "No worries! Enjoy your pizza! 🍕")
        else:
            print(Fore.RED + "I didn't understand that.")

    else:
        print(
            Fore.RED +
            "Sorry, I don't have recommendations for that type of pizza."
        )

def pizza_quiz():
    print(Fore.CYAN + "\n🍕 PIZZA QUIZ 🍕")

    score = 0

    print(Fore.YELLOW + "Question 1: What is the main ingredient in pizza dough?")
    print("A. Flour")
    print("B. Chocolate")
    print("C. Rice")

    answer = input("Your answer: ").lower()

    if answer == "a" or answer == "flour":
        print(Fore.GREEN + "Correct! 🎉")
        score += 1
    else:
        print(Fore.RED + "Oops! The answer is Flour.")

    print(Fore.YELLOW + "\nQuestion 2: Which topping is usually made from milk?")
    print("A. Cheese")
    print("B. Mushroom")
    print("C. Olive")

    answer = input("Your answer: ").lower()

    if answer == "a" or answer == "cheese":
        print(Fore.GREEN + "Correct! 🎉")
        score += 1
    else:
        print(Fore.RED + "Oops! The answer is Cheese.")

    print(Fore.CYAN + f"\nYour score is {score}/2! 🍕")

def pizza_info():
    print(Fore.CYAN + "\n🍕 ABOUT PIZZA 🍕")
    print(Fore.GREEN + "Pizza is a popular food made with dough,")
    print(Fore.GREEN + "tomato sauce, cheese, and different toppings.")
    print(Fore.GREEN + "It can be made in many different styles and flavors!")

def chat():
    print(Fore.CYAN + "🍕 Hello! I'm your Pizza Assistant!")
    print(Fore.YELLOW + "I can help you choose pizzas and learn fun pizza facts.")

    name = input(Fore.YELLOW + "What's your name? ")
    print(Fore.GREEN + f"Nice to meet you, {name}! 🍕")

    show_help()

    while True:
        user_input = input(Fore.YELLOW + "\nYou: ")
        user_input = user_input.lower()

        if "recommend" in user_input or "pizza" in user_input:
            recommend_pizza()

        elif "topping" in user_input:
            suggest_toppings()

        elif "joke" in user_input or "funny" in user_input:
            pizza_joke()

        elif "quiz" in user_input:
            pizza_quiz()

        elif "about" in user_input or "information" in user_input:
            pizza_info()

        elif "help" in user_input:
            show_help()

        elif "exit" in user_input or "quit" in user_input or "bye" in user_input:
            print(Fore.CYAN + "Goodbye! Have a great pizza day! 🍕")
            break

        else:
            print(
                Fore.RED +
                "I'm sorry, I didn't understand that. "
                "Type 'help' to see what I can do."
            )


if __name__ == "__main__":
    chat()