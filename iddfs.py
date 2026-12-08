
def dls(graph, node, goal, limit, path):

    print("Visiting:", node, "Depth:", limit)

    if node == goal:
        return path

    if limit <= 0:
        return None

    for neighbour in graph[node]:
        if neighbour not in path:

            result = dls(
                graph, neighbour, goal,
                limit - 1, path + [neighbour]
            )

            if result is not None:
                return result

    return None


def iddfs(graph, start, goal):

    for depth in range(len(graph) + 1):

        print("\nDepth Limit:", depth)

        result = dls(graph, start, goal, depth, [start])

        if result is not None:
            print("\nPath Found:", result)
            print("Total Cost:", len(result) - 1)
            return

    print("Goal not reachable")


# Main Function

graph = {}

n = int(input("Enter number of nodes: "))
m = int(input("Enter number of edges: "))

print("Enter edges (source destination):")

for i in range(m):
    u, v = input().split()

    if u not in graph:
        graph[u] = []

    if v not in graph:
        graph[v] = []

    graph[u].append(v)
    graph[v].append(u)

start = input("Enter start node: ").strip()
goal = input("Enter goal node: ").strip()

iddfs(graph, start, goal)
