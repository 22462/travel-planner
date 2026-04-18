import heapq


campus_map = {
    "Hostel": {"Canteen": 5, "Library": 10},
    "Canteen": {"Hostel": 5, "Lecture Hall": 8},
    "Library": {"Hostel": 10, "Lecture Hall": 3},
    "Lecture Hall": {"Canteen": 8, "Library": 3, "Lab": 4},
    "Lab": {"Lecture Hall": 4}
}


crowd_level = {
    ("Hostel", "Canteen"): 3,
    ("Canteen", "Lecture Hall"): 5,
    ("Hostel", "Library"): 2,
    ("Library", "Lecture Hall"): 1,
    ("Lecture Hall", "Lab"): 2
}


class NavigationAgent:

    def __init__(self, graph):
        self.graph = graph

    
    def find_path(self, start, goal, preference="shortest"):
        queue = [(0, start, [])]
        visited = set()

        while queue:
            (cost, node, path) = heapq.heappop(queue)

            if node in visited:
                continue

            path = path + [node]
            visited.add(node)

            if node == goal:
                return cost, path

            for neighbor, distance in self.graph[node].items():

                if preference == "less_crowded":
                    crowd = crowd_level.get((node, neighbor), 1)
                    total_cost = cost + distance + crowd
                else:
                    total_cost = cost + distance

                heapq.heappush(queue, (total_cost, neighbor, path))

        return float("inf"), []


agent = NavigationAgent(campus_map)

start = input("Enter starting location: ")
goal = input("Enter destination: ")
preference = input("Preference (shortest / less_crowded): ")

cost, path = agent.find_path(start, goal, preference)

print("\nOptimal Path:", " -> ".join(path))
print("Total Cost:", cost)
