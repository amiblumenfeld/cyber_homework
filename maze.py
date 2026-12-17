import random
def maze_creation(size):
    maze = [[0 for _ in range(size)] for _ in range(size)]
    for i in range(size):
        for j in range(size):
            num = random.randint(0, 1)
            if num == 0:
                maze[i][j]=True
            else:
                maze[i][j]=False
    maze[0][0] = True
    maze[size-1][size-1] = True
    return maze

def solve_maze(maze, size, dfs, visit):
    # End of the maze - Exit
    if not dfs:
        return False

    place_x = dfs[-1][0]
    place_y = dfs[-1][1]

    # Beginning becomes false - Exit
    if place_x == size - 1 and place_y == size - 1:
        return True

    # Down
    if place_x + 1 < size and [place_x + 1, place_y] not in visit and [place_x + 1, place_y] not in dfs and maze[place_x + 1][place_y] == True:
        place_x += 1
        dfs.append([place_x, place_y])
        return solve_maze(maze, size, dfs, visit)

    # Right
    elif place_y + 1 < size and [place_x, place_y + 1] not in visit and [place_x, place_y + 1] not in dfs and maze[place_x][place_y + 1] == True:
        place_y += 1
        dfs.append([place_x, place_y])
        return solve_maze(maze, size, dfs, visit)

    # Up
    elif place_x - 1 >= 0 and [place_x - 1, place_y] not in visit and [place_x - 1, place_y] not in dfs and maze[place_x - 1][place_y] == True:
        place_x -= 1
        dfs.append([place_x, place_y])
        return solve_maze(maze, size, dfs, visit)

    # Left
    elif place_y - 1 >= 0 and [place_x, place_y - 1] not in visit and [place_x, place_y - 1] not in dfs and maze[place_x][place_y - 1] == True:
        place_y -= 1
        dfs.append([place_x, place_y])
        return solve_maze(maze, size, dfs, visit)

    # Backtracking
    else:
        visit.append(dfs.pop())
        return solve_maze(maze, size, dfs, visit)

def main():
    #Tests:
    # Maze 1 - Solvable, winding path with dead ends
    Maze1 = [
        [True, True, False, False, False, False, False],
        [False, True, True, True, False, True, False],
        [False, False, False, True, False, True, False],
        [True, True, True, True, False, True, True],
        [True, False, False, False, False, False, True],
        [True, True, True, True, True, True, True],
        [False, False, False, False, False, False, True]]

    # Maze 2 - Solvable, several branches
    Maze2 = [
        [True, True, True, False, False, False, False],
        [False, False, True, True, True, False, False],
        [True, True, True, False, True, True, False],
        [True, False, False, False, False, True, False],
        [True, True, True, True, False, True, True],
        [False, False, False, True, False, False, True],
        [False, False, False, True, True, True, True]]

    # Maze 3 - Impossible, two separated areas
    Maze3 = [
        [True, True, True, False, False, False, False],
        [True, False, True, False, False, False, False],
        [True, True, True, False, False, False, False],
        [False, False, False, True, True, True, False],
        [False, False, False, True, False, True, False],
        [False, False, False, True, True, True, True],
        [False, False, False, False, False, False, True]]

    # Maze 4 - Impossible, almost reaches the exit
    Maze4 = [
        [True, True, False, False, False, False, False],
        [False, True, True, True, False, False, False],
        [False, False, False, True, False, True, True],
        [True, True, False, True, False, True, False],
        [True, False, False, False, False, True, True],
        [True, True, True, True, True, False, True],
        [False, False, False, False, True, False, True]]

    # Maze 5 - Solvable, multiple possible routes
    Maze5 = [
        [True, True, True, False, True, True, True],
        [False, False, True, False, True, False, True],
        [True, True, True, True, True, False, True],
        [True, False, False, False, False, False, True],
        [True, True, True, True, True, True, True],
        [False, False, False, False, False, False, True],
        [True, True, True, True, True, True, True]]
    solve_maze (Maze1, 7, [[0,0]], []) == True
    solve_maze (Maze2, 7, [[0,0]], []) == True
    solve_maze (Maze3, 7, [[0,0]], []) == False
    solve_maze (Maze4, 7, [[0,0]], []) == False
    solve_maze (Maze5, 7, [[0,0]], []) == True

    try:
        size = int(input ("enter a number for the maze size: "))
        if size <= 0:
            raise ValueError
        maze = maze_creation(size)
        print(maze)
        
        if solve_maze (maze, size, [[0,0]], []):
            print ("maze can be solved")
        else:
            print("maze is impossible to be solved")
    except ValueError:
            print("Value Error")
            return
    except RecursionError:
            print("Recursion Error")
            return
    except Exception:
            print("There is a bug")
            return
    
if __name__ == "__main__":
    main()