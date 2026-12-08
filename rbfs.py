import math

def rbfs(graph, heuristic, node, goal, cost, path, f_limit, f_node):

    print("Visiting:", node, "Cost:", cost)

    if node == goal:
        return (path, cost), f_node

    successors = []

    for neigh, weight in graph[node]:

        if neigh not in path:

            new_cost = cost + weight
            f = max(new_cost + heuristic[neigh], f_node)

            successors.append([f, new_cost, neigh, path + [neigh]])

    if len(successors) == 0:
        return None, math.inf

    while True:

        successors.sort()

        best = successors[0]

        if best[0] > f_limit:
            return None, best[0]

        if len(successors) > 1:
            alternative = successors[1][0]
        else:
            alternative = math.inf

        result, new_f = rbfs(
            graph, heuristic, best[2], goal,
            best[1], best[3],
            min(f_limit, alternative), best[0]
        )

        best[0] = new_f

        if result is not None:
            return result, new_f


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
    heuristic[node] = int(input("Enter h(" + node + "): "))


start = input("Enter start node: ").strip()
goal = input("Enter goal node: ").strip()

result, f = rbfs(
    graph, heuristic, start, goal,
    0, [start], math.inf, heuristic[start]
)

if result is not None:

    path, cost = result

    print("\nOptimal Path:", path)
    print("Total Cost:", cost)

else:
    print("Goal not reachable")