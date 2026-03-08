import random

# 1 - Massive Data Lists (50 items each)
subjects = [
    "Shahrukh Khan", "Virat Kohli", "Nirmala Sitharaman", "A Mumbai cat", "A Group of Monkeys", 
    "Prime Minister Modi", "Auto Rickshaw Driver From Delhi", "The CEO of Google", "A High Court Judge", "A Dancing Robot",
    "Elon Musk", "A Local Halwai", "A Sleepy Security Guard", "A Tech Support Scammer", "An Angry Landlord", 
    "A Hungry YouTuber", "A Zomato Delivery Boy", "A Gym Freak", "The Indian Cricket Team", "A NASA Scientist",
    "A Bollywood Director", "A Flying Saucer", "A Street Dog from Bangalore", "The President of Mars", "A Crypto Trader",
    "A School Teacher", "An AI Assistant", "A Ghost from Old Delhi", "The Richest Man in Asia", "A Professional Sleeper",
    "A Tea Stall Owner", "A Wedding Photographer", "A Fashion Influencer", "A Traffic Cop", "A Subway Sandwich Artist",
    "A Hacker in a Hoodie", "A Group of Tourists", "A Yoga Instructor", "A Software Engineer on Notice Period", "A Retired Spy",
    "A Talking Parrot", "A Pizza Delivery Ninja", "A Stock Market Expert", "A Stand-up Comedian", "A Village Sarpanch",
    "The Minister of Dreams", "A Professional Queue Stander", "A Time Traveler", "A Lost Penguin in Goa", "A Superhero in Pajamas"
]

actions = [
    "launches", "cancels", "dances with", "eats", "declares war on", "orders", "celebrates", 
    "accidentally joins", "steals a selfie with", "complains about", "forgets the password of", "challenges a pigeon to", 
    "signs a treaty with", "bans the use of", "invests billions in", "discovers a secret portal in", "wins a gold medal for",
    "replaces the Parliament with", "sues a random stranger for", "gets stuck inside", "announces a 200% tax on", "invents a new type of",
    "mistakes a celebrity for", "buys the entire stock of", "leaks the blueprint of", "proposes a law against", "starts a protest near",
    "borrows a pen from", "organizes a flash mob at", "finds a hidden treasure in", "gets kicked out of", "is caught sleeping at",
    "teaches Python to", "claims to be the owner of", "demands a refund for", "wins an argument with", "creates a viral meme about",
    "is seen flying over", "breaks the world record for", "converts a garage into", "unveils a statue of", "donates a helicopter to",
    "scolds a robot for", "hides inside", "performs a magic trick at", "rewrites the history of", "escapes from",
    "shadowboxes with", "takes a nap inside", "renames the city after"
]

places_or_thing = [
    "at Red Fort", "in Mumbai Local Train", "a plate of samosa", "inside Parliament", "at Ganga Ghat", 
    "during IPL Match", "at India Gate", "a viral Reels video", "a local Chai tapri", "a rickshaw stuck in traffic",
    "an empty Metro coach", "a plate of extra spicy momos", "the Metaverse", "a black hole", "a crowded wedding buffet",
    "the middle of the Thar Desert", "a 5-star hotel's kitchen", "an international space station", "a secret underground bunker", "the back seat of a bus",
    "a pile of crypto coins", "the depths of the Indian Ocean", "a WhatsApp family group", "a noisy fish market", "the top of Burj Khalifa",
    "a box of stolen sweets", "an old library in Kolkata", "a mountain of dirty laundry", "the Amazon rainforest", "a Zoom call with the CEO",
    "a haunted bungalow in Shimla", "the parking lot of a mall", "a field of sunflowers", "a suitcase full of fake notes", "the world's smallest house",
    "a cricket stadium in Melbourne", "a software park in Hyderabad", "the set of a reality show", "a futuristic city on Moon", "a high-speed bullet train",
    "a container ship in Suez Canal", "the middle of a traffic jam", "a box of pizza crusts", "an antique shop in Chor Bazaar", "a luxury private jet",
    "the VIP lounge of an airport", "a remote village in Ladakh", "the server room of a bank", "a gym full of mirrors", "a dream inside a dream"
]

print("--- Welcome to the Auto-Saving News Generator! 📰 ---")

# 2 - Start the headline Generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places_or_thing)

    headline = f"Breaking News: {subject} {action} {place}"
    print(f"\n🔥 {headline}")

    # --- AUTO SAVE LOGIC ---
    # Har headline apne aap save ho jayegi
    with open("headlines.txt", "a") as file:
        file.write(headline + "\n")
    print("💾 (Automatically saved to headlines.txt)")

    # Agla generate karne ke liye sirf ek baar puchna padega
    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()
    if user_input == "no":
        break

print("\nAll headlines have been secured. Have a fun day! ✨")