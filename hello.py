print("Hello world")

with open("states.txt", "r", encoding="utf-8") as state_file:
    states = {line.strip() for line in state_file if line.strip()}

name = input("What is your name? ")
city_or_town = input("What city or town do you live in? ")

state = input("What state do you live in? ").strip()
while state.title() not in states:
    print("That does not appear to be a valid US state. Please enter the full state name.")
    state = input("What state do you live in? ").strip()
state = state.title()

print(f"Welcome {name}")
print(f"You live in {city_or_town}, {state}.")
