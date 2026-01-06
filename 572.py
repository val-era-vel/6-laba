n = int(input())
teams_stats = {}

for i in range(n):
    game = input().split(';')
    team1 = game[0]
    score1 = int(game[1])
    team2 = game[2]
    score2 = int(game[3])

    if team1 not in teams_stats:
        teams_stats[team1] = [0, 0, 0, 0, 0]
    if team2 not in teams_stats:
        teams_stats[team2] = [0, 0, 0, 0, 0]

    teams_stats[team1][0] += 1
    teams_stats[team2][0] += 1

    if score1 > score2:
        teams_stats[team1][1] += 1
        teams_stats[team1][4] += 3
        teams_stats[team2][3] += 1
    elif score1 < score2:
        teams_stats[team2][1] += 1
        teams_stats[team2][4] += 3
        teams_stats[team1][3] += 1
    else:
        teams_stats[team1][2] += 1
        teams_stats[team1][4] += 1
        teams_stats[team2][2] += 1
        teams_stats[team2][4] += 1

for team in teams_stats:
    s = teams_stats[team]
    print(f"{team}: {s[0]} {s[1]} {s[2]} {s[3]} {s[4]}")




    





