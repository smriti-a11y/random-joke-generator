
import requests

while True:
    response = requests.get(
        "https://v2.jokeapi.dev/joke/Any?safe-mode"
    )

    joke = response.json()

    if joke["type"] == "single":
        print(joke["joke"])
    else:
        print(joke["setup"])
        print(joke["delivery"])

    choice = input("Press Enter for another joke or type q to quit: ")

    if choice.lower() == "q":
        print("Thanks for using Random Joke Generator!")
        break
