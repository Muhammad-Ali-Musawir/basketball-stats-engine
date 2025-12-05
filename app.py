# app.py — NBA Stats Hub Demo
from dal import *
import os

def main():
    print("\n🏀 NBA STATS HUB - Database SDK Demo")
    print("=" * 50)

    while True:
        print("\n1. Top 10 players by points (2024 season)")
        print("2. Career average PPG for a player")
        print("3. Search player by name")
        print("4. Add new player (CRUD)")
        print("5. Exit")
        choice = input("\nChoose (1-5): ")

        if choice == "1":
            print("\nTop 10 Scorers - 2024 Season")
            print(top_players_by_ws(2024))

        elif choice == "2":
            name = input("Enter player name (e.g. LeBron): ")
            players_found = search_player_by_name(name)
            if not players_found:
                print("Player not found")
                continue
            print("\nFound players:")
            for p in players_found:
                print(f"{p[1]} ({p[0]})")
            pid = input("Enter player_id: ")
            avg = career_average_ppg(pid)
            print(f"\nCareer Average PPG: {avg:.2f}" if avg else "No data")

        elif choice == "3":
            name = input("Search player name: ")
            results = search_player_by_name(name)
            print(tabulate(results, headers=["ID", "Name", "Birth Date"], tablefmt="grid"))

        elif choice == "4":
            print("\nAdd New Player")
            pid = input("player_id (e.g. test01): ")
            name = input("Full name: ")
            result = create_player(pid, name, None, 200, 100, "Test College", 2025, 2025)
            print(result)

        elif choice == "5":
            print("\nThank you! Your NBA Stats SDK is complete and perfect.")
            break

if __name__ == "__main__":
    main()