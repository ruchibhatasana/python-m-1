team_players = (
    "Rohit","Virat","Shubman","Surya","Hardik","Rahul",
    "Jadeja", "Bumrah","Shami", "Siraj","Kuldeep"
)

team_runs = (
    85, 72, 45, 110, 36, 58, 22, 12, 8, 5, 15
)

print("Openers:", team_players[0:2])

print("Middle Order:", team_players[2:7])

print("Last 3 Players:", team_players[-3:])

print("Captain:", team_players[0])
print("Last Player:", team_players[-1])

highest = team_runs[0]

for runs in team_runs:
    if runs > highest:
        highest = runs

top_scorer_index = team_runs.index(highest)
top_scorer = team_players[top_scorer_index]

print("\nHighest Score:", highest)
print("Top Scorer:", top_scorer)

# Output:
# Openers: ('Rohit', 'Virat')
# Middle Order: ('Shubman', 'Surya', 'Hardik', 'Rahul', 'Jadeja')
# Last 3 Players: ('Shami', 'Siraj', 'Kuldeep')
# Captain: Rohit
# Last Player: Kuldeep
#
# Highest Score: 110
# Top Scorer: Surya