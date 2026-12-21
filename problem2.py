# initial coordinates 
x=0
y=0

# initial steps 0 
steps = 0

# visit status 
visited = set()
visited.add((x,y))
firstRevisit = None

# fuel 
fuel = int(input())

# fuel validation 
if fuel < 1 or fuel > 1000:
    print("Fuel must be between 1-1000")
    exit()
    
# treasure axis split 
treasure = input().split()
tx = int(treasure[0])
ty = int(treasure[1])

if tx == 0 and ty == 0:
    print("Invalid treasure position")
    exit()

if abs(tx) > 100 or abs(ty) > 100:
    print("Invalid treasure coordinates")
    exit()
    
    
# directions
route = input().split() 
# initial status 
status = "FINISHED"

# route lenght  
if len(route) > 100:
    print("Too many moves")
    exit()

# moves are divided for direction and distance  
for move in route:
    # 1st index got drection like UDLR
    direction = move[0]
    
    # 2nd index got distance like 1234
    distance = int(move[1:])
    
    
    if direction not in ["U", "D", "L", "R"]:
        print("Invalid direction")
        exit()

    if distance < 1 or distance > 50:
        print("Invalid distance")
        exit()
        
    # making the robot move   
    for i in range(distance):

        if fuel == 0:
            status = "OUT OF FUEL"
            break

        if direction == "U":
            y += 1
        elif direction == "D":
            y -= 1
        elif direction == "R":
            x += 1
        elif direction == "L":
            x -= 1

        # for every move step increase and fuel decrease in every iteration 
        steps += 1
        fuel -= 1
        
        # position is set 
        position = (x, y)

        # checking if the postion revisited  
        if position in visited:
            if firstRevisit is None:
                firstRevisit = position
        else:
            visited.add(position)
        
        # if the destination is achieved  
        if x == tx and y == ty:
            status = "FOUND"
            break

    if status != "FINISHED":
        break



# final outputs  
print(status)
print("Position:", (x, y))
print("Steps:", steps)
print("Distinct cells:", len(visited))
print("First revisit:", firstRevisit)