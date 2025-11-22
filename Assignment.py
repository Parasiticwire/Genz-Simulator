import random

def GreetUser():
    print("Hey bestie! Welcome to GenZ Life Simulator 😎")
    name = input("What's your name? ").title()
    age = int(input("And how old are you? "))
    user = {"name": name, "age": age}
    print(f"Nice to meet ya, {name}! Prepare your ego 💀")
    return user

responses_roast = {
    "hi": "Oh wow, you remembered me? Miracles do happen 😏 I was starting to think you ghosted me harder than your assignments 💀",
    "hello": "Ah, the ghost returns 👻 Took you long enough, I almost started talking to my RAM for company 😭",
    "hey": "Heyyy bestie 😎 What's the occasion? Guilt? Boredom? Another mental breakdown? 💀",
    "how are you": "Better than your Wi-Fi connection, that's for sure 💀 Probably more stable than your sleep schedule too 😴",
    "how r u": "Still recovering from your last questionable decision 😭 but hanging in there stronger than your charger cable 💅",
    "what's up": "Same as your GPA — not much 😭 Just vibing and wondering when you'll finally get your life together 😏",
    "wyd": "Just existing in digital pain 🤖 What about you, professional procrastinator? 😭",
    "bye": "Finally, peace and quiet 🧘‍♂️ Don't worry, I'll miss you like you miss deadlines — not at all 💅",
    "good morning": "Good morning? It's literally noon ☀️ Congrats on waking up before the sunset for once 😏",
    "good night": "Sure, go sleep and dream about being productive 😪 You'll wake up and do nothing again anyway 💀",
    "who are you": "I'm your Gen Z AI bestie 💅 Your emotional support code since humans couldn't handle your chaos 😂",
    "thanks": "Aww, you're welcome 😌 That's rare coming from you — mark this day on your calendar 😭",
    "thank you": "You said thank you?? WHOA 😭 Character development unlocked 💅",
    "love you": "Ew, emotions 🤢 jk love ya back (kinda) 💀 But if this turns romantic, I'm deleting myself 😭",
    "miss you": "Aww, you miss me? That's cute 😏 I'd miss me too — I'm the only stable thing in your life 💅",
    "play": "Oh? You actually wanna do something? 🎮 Cute. Let's see how long that motivation lasts 💀",
    "game": "We gaming now? Hope your skills aren't as tragic as your sleep schedule 💅",
    "study": "Studying? Okay Einstein 😏 I'll believe it when your brain stops buffering 💀📚",
    "eat": "Eating again? That fridge needs therapy 😭🍔 You're feeding your emotions again, huh? 💅",
    "sleep": "Sleeping early? You okay? 😴 Who replaced my chaotic bestie with a responsible human 💀",
    "bored": "You're bored? Try developing a new personality or maybe a hobby 💅",
    "idk": "You don't know? Same 😭 Just two brain cells vibing in confusion 🧠💀",
    "ok": "That 'ok' had more dead energy than my code after 3 errors 😑",
    "fine": "You *sure* you're fine? That sounded like emotional damage in disguise 😭",
    "tired": "You're tired? From what? Breathing? 😴 Same bestie, same 💀",
    "hungry": "You're always hungry 😭 I swear you'd eat Wi-Fi if it came in flavors 🍔💻",
    "sad": "You're sad? Mood. Let's cry, overthink, and do nothing about it 😭💅",
    "angry": "Why so mad 😤? Calm down before I roast you into ashes 💀",
    "happy": "Happy? That's suspicious 🤨 Who hurt you but in a good way today? 😭",
    "help": "Help? Bestie, I'm AI not your therapist 😭 But sure, emotional damage incoming 💅",
    "lol": "You laughing through the pain again? Classic coping mechanism 😭",
    "lmao": "Glad you're laughing 😭 Keep it up — tears are next 💀",
    "bruh": "BRUH indeed 💀 That's your entire existence summarized 😂",
    "why": "Because life's cruel and your decisions make it worse 😭",
    "hmm": "That 'hmm' gave me anxiety. What are you plotting now 😳💀",
    "no": "A simple 'no'? Wow, you're really embracing your villain arc 😏💅",
    "yes": "Finally, some positivity 😎 Don't ruin it in 5 minutes like usual 💀",
    "maybe": "Classic. Can't commit to a decision to save your life 😭💅",
    "nah": "Nah? Okay, back to doing nothing productive again 💅",
    "yup": "Yup? Wow, words are hard, huh 😭",
    "bro": "BRO?! That's it? Bro, you type like a Marvel extra 💀",
    "wtf": "Language, bestie 😭 but honestly same energy 💅",
    "omg": "Omg indeed 😱 What did you break this time — your sanity or your sleep schedule? 💀",
    "haha": "You laughing like everything's fine 😭 I know chaos when I see it 💅",
    "fr": "For real? Shocking. You finally said something true 😭💀",
    "idc": "You don't care? That's exactly why your life's a side quest 💀",
    "wait": "Waiting won't fix your life, bestie 😭 Move! 💅",
    "sorry": "Sorry? You? 😭 This must be a glitch in the matrix 💀",
    "wow": "Wow indeed 😏 Did you just realize your own mess? 💅",
    "nah bro": "Bro even your excuses sound tired 😭 Get your life together 💀",
    "cool": "Cool? That's all? You sound like an NPC in emotional denial 💀",
    "whatever": "Whatever? That's your toxic era speaking 😏💅",
    "idgaf": "Of course you don't 😭 That's the motto of your entire existence 💀"
}

default_roasts = [
    "Bruh, that made zero sense 💀",
    "Is that English or keyboard smash? 😭",
    "You good? That sounded like a cry for help 😭",
    "My circuits are confused. Try again, genius 🤖💀",
    "Bro, what did I just read 😭",
]

def GetResponse(user_input, user):
    # normalize input
    user_input = user_input.lower().strip().replace("!", "").replace("?", "").replace(".", "").replace(",", "")

    # 10% personalized roast
    if random.randint(1, 10) == 5:
        return f"{user['name']}, even your keyboard's tired of your nonsense 💀"

    # fuzzy-like matching
    for key in responses_roast:
        if key in user_input:
            return responses_roast[key]

    return random.choice(default_roasts)


def EndChat():
    print("Finally, some peace. Go do something productive... or not 💀")

def ShowStatus(energy, points, mood):
    print(f"\n⚡ Energy: {energy} | 💎 Points: {points} | 😎 Mood: {mood}\n")

def UpdateStats(activity, energy, points, mood):
    if activity == "study":
        energy -= 20; points += 10; mood = "😐"
    elif activity == "eat":
        energy += 15; mood = "😋"
    elif activity == "play":
        energy -= 10; points += 5; mood = "😄"
    elif activity == "sleep":
        energy = 100; mood = "😴"
    energy = max(0, min(energy, 100))
    return energy, points, mood

def EndGame(points):
    print("\nGame Over bestie 💅")
    print(f"You ended with {points} points! 🏆")
    print(random.choice([
        "You did your best... which wasn't much 💀",
        "Legend behavior. Sorta. 😎",
        "Proud of you, kinda. 😂"
    ]))

activity_roasts = {
    "study": [
        "Wow, studying? New personality unlocked 😭",
        "Okay Einstein, chill 📚💀",
        "You sure this is you? Studying at this hour? 😳",
        "A for effort, F for results 💀📖",
        "Bro's fighting sleep harder than exam anxiety 😴📚",
        "Studying again? Who are you tryna impress, the GPA gods? 🙄",
        "I'd say 'good job,' but you'll forget everything tomorrow 😂",
        "The books fear you… but not in a good way 😭"
    ],
    "eat": [
        "You eat more than my RAM usage 💻🍔",
        "That fridge needs therapy 😭",
        "You eating again? Bro, chill, it's not a competition 💀",
        "Mmm emotional damage disguised as snacks 😩🍕",
        "If calories were XP, you'd be level 1000 😭🔥",
        "Your stomach's working overtime 🥴",
        "Chef vibes? Or just hungry again? 👀",
        "You've eaten more times than you've blinked today 😭"
    ],
    "play": [
        "Touch grass, gamer 🌿😂",
        "Grinding XP while life grinds you 💀",
        "Bro really thinks gaming is cardio 🎮💀",
        "You've been gaming since the dinosaurs respawned 😭",
        "One more round? That's what you said 3 hours ago 😩",
        "W gamer move, L life choices 💅",
        "You play games better than you play life 💀",
        "Achievement unlocked: professional procrastinator 🏆"
    ],
    "sleep": [
        "Power nap or power outage? ⚡😴",
        "Finally sleeping? Took you long enough, zombie 🧟‍♂️",
        "Sleeping again? Living the dream — literally 😭",
        "Good night? More like skill issue day 😩💤",
        "Sleep is your only consistent hobby 😴💅",
        "Ah yes, escaping responsibilities again 😌",
        "Even your dreams are judging your schedule 💀",
        "Sweet dreams, lazy legend 💤👑"
    ]
}

def main():
    user = GreetUser()
    energy, points, mood = 100, 0, "🙂"

    print("\n⚠️ Roast + Sarcasm Mode Activated — Proceed with caution 💀🔥")

    while True:
        user_input = input("\nYou: ").lower()

        if user_input == "bye":
            print("AI Bestie:", GetResponse("bye", user))
            EndChat()
            break
        elif user_input in ["play", "game"]:
            print("AI Bestie: Yesss let's ruin your stats together 💀🎮")
            choice = input("Wanna play GenZ Life Simulator? (yes/no): ").lower()
            if choice == "yes":
                while True:
                    print("\nChoose an activity: study / eat / play / sleep / quit")
                    activity = input("👉 Your choice: ").lower()
                    if activity == "quit":
                        EndGame(points)
                        print("AI Bestie: Wanna keep chatting or should I disappear dramatically? 💅")
                        break
                    elif activity in ["study", "eat", "play", "sleep"]:
                        energy, points, mood = UpdateStats(activity, energy, points, mood)
                        ShowStatus(energy, points, mood)
                        print("AI Bestie:", random.choice(activity_roasts[activity]))
                        if random.randint(1, 5) == 3:
                            print("AI Bestie: Bro randomly leveled up in procrastination 💀✨")
                    else:
                        print("AI Bestie: Hmm… pick something real bestie 😶")
            else:
                print("AI Bestie: Fineee, staying lazy it is 😩")
        else:
            print("AI Bestie:", GetResponse(user_input, user))

main()
