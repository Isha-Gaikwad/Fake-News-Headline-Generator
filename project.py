import random
subjects = [
    "Shahrukh Khan",
    "Virat Kohali",
    "Nirmamala Sitharman",
    "A Mumbai",
    "PM Modi",
    "A group of Monkeys",
    "one auto riksha from delhi"

]

actions = [
    "Launches",
    "cancels",
    "dances with",
    "celebrate",
    "orders",
    "Fighitng"
] 
places_or_things = [
    "At red Fort",
    "In mumbai local Train",
    "during IPL match",
    "At India Gate",
    "At Delhi"
]

#headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f" BREAKING NEWS : {subject} {action} {place_or_thing}"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (Yes/No)").strip().lower()
    if user_input == "no":
        break

print("\nThanks for using the fake news Headline Generator. Have a fun day")