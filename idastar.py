import math

def dfs(graph, heuristic, node, goal, cost, path, bound):

    f = cost + heuristic[node]

    print("Visiting:", node, "Cost:", cost, "F:", f)

    if f > bound:
        return f

    if node == goal:
        return path, cost

    min_cost = math.inf

    for neigh, weight in graph[node]:

        if neigh not in path:

            res = dfs(
                graph, heuristic, neigh, goal,
                cost + weight, path + [neigh], bound
            )

            if isinstance(res, tuple):
                return res

            min_cost = min(min_cost, res)

    return min_cost


def idastar(graph, heuristic, start, goal):

    bound = heuristic[start]

    while True:

        print("\nThreshold:", bound)

        result = dfs(
            graph, heuristic, start, goal,
            0, [start], bound
        )

        if isinstance(result, tuple):

            path, cost = result

            print("\nOptimal Path:", path)
            print("Total Cost:", cost)
            return

        if result == math.inf:
            print("Goal not reachable")
            return

        bound = result


# Main Function

graph = {}

n = int(input("Enter number of nodes: "))
m = int(input("Enter number of edges: "))

print("Enter edges (source destination cost):")

for i in range(m):

    u, v, w = input().split()
    w = int(w)

    if u not in graph:
        graph[u] = []

    if v not in graph:
        graph[v] = []

    graph[u].append((v, w))
    graph[v].append((u, w))


heuristic = {}

print("Enter heuristic values:")

for node in graph:
    h = int(input("Enter heuristic of " + node + ": "))
    heuristic[node] = h


start = input("Enter start node: ").strip()
goal = input("Enter goal node: ").strip()

idastar(graph, heuristic, start, goal)