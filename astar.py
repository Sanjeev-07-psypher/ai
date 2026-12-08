
import heapq

def astar(graph, heuristic, start, goal):

    pq = [(heuristic[start], 0, start, [start])] #(f_cost, actual_cost, current_node, path)
    visited = set()

    while pq:
        f, cost, node, path = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)

        print("Visiting:", node, "Cost:", cost, "f:", f)

        if node == goal:
            print("\nOptimal Path:", path)
            print("Total Cost:", cost)
            return

        for neighbour, weight in graph.get(node, []):
            if neighbour not in visited:

                new_cost = cost + weight
                new_f = new_cost + heuristic[neighbour]

                heapq.heappush(
                    pq,
                    (new_f, new_cost, neighbour,
                     path + [neighbour])
                )

    print("Goal not reachable")


# Main Function

graph = {}
heuristic = {}

n = int(input("Enter number of nodes: "))
m = int(input("Enter number of edges: "))

print("Enter edges (source destination cost):")

for i in range(m):
    u, v, w = input().split()
    w = int(w)

    if w < 0:
        print("Negative edge costs are not allowed")
        exit()

    if u not in graph:
        graph[u] = []

    if v not in graph:
        graph[v] = []

    graph[u].append((v, w))
    graph[v].append((u, w))

print("\nEnter heuristic values:")

for i in range(n):
    node = input("Enter node: ").strip()
    h = int(input("Enter heuristic: "))
    heuristic[node] = h

start = input("Enter start node: ").strip()
goal = input("Enter goal node: ").strip()

astar(graph, heuristic, start, goal)
