
team_players = (
    "Rohit",
    "Virat",
    "Gill",
    "Rahul",
    "Surya",
    "Hardik",
    "Jadeja",
    "Bumrah",
    "Shami",
    "Siraj",
    "Kuldeep"
)

reserves = ("Dhoni", "Ishan", "Rinku")

full_squad = team_players + reserves

print("Total Squad Size:", len(full_squad))

print("\nFull Squad:")
for player in full_squad:
    print(player)