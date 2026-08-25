print("Hello! I am an AI bot!")
name = input("What's your name? : ")
print(f"Nice to meet you, {name}!\n")

chatting = True

while chatting:
    mood = input("How are you feeling today? (good/bad/okay) : ").lower()
    
    if mood == "good":
        print("I'm glad to hear that! Keep up the great mood!")
    elif mood == "bad":
        print("I'm sorry to hear that. I hope your day gets better!")
    elif mood == "okay":
        print("Sometimes it's hard to put feelings into words. I hope your day improves!")
    else:
        print("I don't recognize that emotion, but I hope you're doing well!")

    print("\nLet's talk about something else!")
    topic = input("What is your favorite topic? e.g. (sports/gaming/music) : ").lower()
    
    if topic == "sports":
        print("Sports are great for staying active and building teamwork!")
    elif topic == "gaming":
        game = input("Gaming is awesome! What is your favorite game? : ")
        print(f"Nice! {game} sounds really fun to play!")
    elif topic == "music":
        print("Music is fantastic! It always helps you relax.")
    else:
        print(f"{topic.capitalize()} sounds like a really interesting subject!")

    print("\n----------------------------------------")
    repeat = input("Would you like to chat again? (yes/no) : ").lower()
    if repeat != "yes":
        chatting = False
    print("----------------------------------------\n")

print(f"It was nice talking to you, {name}! Goodbye!")