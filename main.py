import sys
import requests
import json
import os
from dotenv import load_dotenv
import time

t = time.time()

load_dotenv()
API_KEY = os.getenv("api_token")
MY_TAG = os.getenv("my_key")


def main():
    tag = ''
    use_me = False

    if (len(sys.argv) > 1):
        if sys.argv[1] == "me":
            use_me = True
        else:
            tag = sys.argv[1]

    if use_me:
        tag = MY_TAG

    if tag == '':
        print("Enter player tag:")
        tag = input().upper()
    
    tag = tag.lstrip("#") # type: ignore

    url = f"https://api.clashroyale.com/v1/players/%23{tag}/battlelog"
    headers = {"Authorization": f"Bearer {API_KEY}"}

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        with open("output.txt", 'w') as f:
            print(json.dumps(data, indent=2), file=f)

        wins = 0
        losses = 0

        for game in data:
            plr_crowns = game["team"][0]["crowns"]
            opponent_crowns = game["opponent"][0]["crowns"]

            if plr_crowns > opponent_crowns:
                wins += 1
            else:
                losses += 1

        win_streak = 0
        if data[0]["team"][0]["crowns"] > data[0]["opponent"][0]["crowns"]:
            for game in data:
                plr_crowns = game["team"][0]["crowns"]
                opponent_crowns = game["opponent"][0]["crowns"]

                if plr_crowns > opponent_crowns:
                    win_streak += 1
                else:
                    break

        percentage = (wins / 30) * 100 if wins > 0 else 0

        print("Data successfully collected.")
        print("Your record in the last 30 games, you have:")
        print("Wins:", wins)
        print("Losses:", losses)
        print(f"Rate of victory: {percentage:.2f}%")
        print()
        print("Your current win streak is", win_streak)
        print()

        plr_cards = {}
        opponent_cards = {}

        for game in data:
            cards = game["team"][0]["cards"]

            for card in cards:
                name = card["name"]
                if name in plr_cards:
                    plr_cards[name] += 1
                else:
                    plr_cards[name] = 1

            cards = game["opponent"][0]["cards"]

            for card in cards:
                name = card["name"]
                if name in opponent_cards:
                    opponent_cards[name] += 1
                else:
                    opponent_cards[name] = 1

        print("Your most used cards:")
        for name, count in my_sort(plr_cards)[:8]:
            print(f"  {name}: {count}")

        print()
        print("Most used cards against you:")
        for name, count in my_sort(opponent_cards)[:8]:
            print(f"  {name}: {count}")
        print()

    else:
        print(f"Error {response.status_code}: {response.text}")
        print(tag)
        sys.exit()

    tw = time.time() - t
    print(f"Time taken: {tw:.2f} seconds")


def my_sort(dic):    
    return sorted(dic.items(), key = lambda s: s[1], reverse=True)


if __name__ == "__main__":
    main()
