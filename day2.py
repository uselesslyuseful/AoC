with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()
placements = ["r", "o", "y", "g", "b", "v", "r", "o", "y", "g", "b", "v"]
distance = 0
location = "r"
for waypoint in content:
    distance += placements[placements.index(location) + 1:].index(waypoint) + 1
    print(location, waypoint, distance)
    location = waypoint
print(distance)

# with open("input.txt", "r", encoding="utf-8") as file:
#     content = file.read()
# placements = ["r", "o", "y", "g", "b", "v"]
# distance = 0
# location = "r"
# waypoints = list(content)
# distance = waypoints.count("r")*6 + (waypoints.count("v")-1)*6 + (waypoints.count("b")-1)*6 + (waypoints.count("g")-1)*6 + (waypoints.count("y")-1)*6 + (waypoints.count("o")-1)*6  
# waypoints = set(waypoints)
# count = sum(1 for waypoint in placements if waypoint in waypoints)
# print(distance + count * 5)