
team_players = (
    "Rohit", "Virat", "Gill", "Rahul", "Surya",
    "Hardik", "Jadeja", "Bumrah", "Shami", "Siraj", "Kuldeep"
)

team_runs = (45, 78, 32, 56, 90, 25, 40, 15, 10, 20, 12)

reserves = ("Dhoni", "Ishan", "Rinku")

team_players = list(team_players)
team_players[6] = reserves[0]
team_players = tuple(team_players)

print("FINAL CRICKET SCORECARD")

total_runs = 0

for i in range(len(team_players)):
    print(team_players[i], "-", team_runs[i])
    total_runs += team_runs[i]

print("Total Runs:", total_runs)