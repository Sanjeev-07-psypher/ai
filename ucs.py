# insert root node into the pq
# remove the element with the highest priority
# if the removed node is the goal node, print total cose and stop the algorithm
# else 
# enqueue all the children of the current node to the priority queue, with their cumulative cost from the root as priority and the current node to the visited list


import heapq

def ucs(graph, start, goal):

    pq = [(0, start, [start])] #(cost, current_node, path)
    visited = set()

    while pq:
        cost, node, path = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)

        print("Visiting:", node, "Cost:", cost)

        if node == goal:
            print("\nOptimal Path:", path)
            print("Total Cost:", cost)
            return

        for neighbour, weight in graph[node]:
            if neighbour not in visited:
                heapq.heappush(
                    pq,
                    (cost + weight, neighbour, path + [neighbour])
                )

    print("Goal not reachable")


# Main Function

graph = {}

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

start = input("Enter start node: ").strip()
goal = input("Enter goal node: ").strip()

ucs(graph, start, goal)
