def getMinimumTime(humanTime, robotTime):

    low = 0
    high = sum(humanTime)

    while low < high:
        guess = (low + high) // 2
        human_load = 0
        fits = True

        for h, r in zip(humanTime, robotTime):
            if r > guess:          # robots too slow → humans must handle
                human_load += h
                if human_load > guess:
                    fits = False
                    break

        if fits:
            high = guess
        else:
            low = guess + 1

    return low


# ----------------- Test Runner -----------------
if __name__ == "__main__":
    # Read first list: human times
    n = int(input("Enter number of orders: ").strip())
    human = []
    print("Enter human processing times one by one:")
    for _ in range(n):
        human.append(int(input().strip()))

    # Read second list: robot times
    m = int(input("Enter number of orders again: ").strip())
    robot = []
    print("Enter robot processing times one by one:")
    for _ in range(m):
        robot.append(int(input().strip()))

    # Run function
    result = getMinimumTime(human, robot)

    # Show result
    print("Minimum total time required =", result)