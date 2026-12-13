import heapq

#Initial and goal states
initial = (2,4,3,
           1,0,6,
           7,5,8)

goal = (1,2,3,
        4,5,6,
        7,8,0)

#Manhattan Distance Heuristic
def heuristic(state):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            row = i // 3
            col = i % 3

            goal_idx = state[i] -1
            goal_row = goal_idx // 3
            goal_col = goal_idx % 3

            distance += abs(row - goal_row)
            distance += abs(col - goal_col)

    return distance

#Generate neighbouring states
def get_neighbours(state):
    neighbours = []

    zero = state.index(0)
    row = zero //3
    col = zero % 3

    moves = [(-1,0), (1,0), (0,-1), (0,1)]

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col <3:
            new_idx = new_row * 3 + new_col

            new_state = list(state)

            new_state[zero], new_state[new_idx] = new_state[new_idx], new_state[zero]
            neighbours.append(tuple(new_state))

    return neighbours

#A* Search Algorithm
def a_star(initial, goal):
    pq = []

    heapq.heappush(pq, (heuristic(initial), 0, initial, []))

    visited = set()
    
    while pq:
        f, g, state, path = heapq.heappop(pq)
        if state in visited:
            continue

        visited.add(state)

        if state == goal:
            return path + [state]

        for neighbour in get_neighbours(state):
            if neighbour not in visited:
                new_g = g + 1
                new_f = new_g + heuristic(neighbour)

                heapq.heappush(pq, (new_f, new_g, neighbour, path + [state]))

    return None

#Display Result
sol = a_star(initial, goal)

if sol: 
    print("Solution found!")
    print("Number of moves: " , len(sol) - 1)

    for state in sol:
        for i in range(0, 9, 3):
            print(state[i:i+3])
        print()

else:
    print("No solution exists!!")


