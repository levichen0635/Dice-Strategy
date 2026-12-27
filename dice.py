import random

def roll_dice():
    return random.randint(1, 6)

# values[k] is the optimal expected score with k+1 rolls.
def best_value(n):
    values = [3.5]
    for _ in range(n-1):
        v = values[-1]
        count = 0
        for i in range(1, 7):
            if i > v:
                count += i*(1/6)
            else:
                count += v*(1/6)
        values.append(count)
    return values


# Play one game of up to n rolls using the optimal strategy.
def play_game(n):
    if n == 1:
        return roll_dice()
    threshold = best_value(n)
    for i in range(n):
        roll = roll_dice()
        if roll >= threshold[n-i-2]:
            return roll
        if n-i-2 < 0:
            return roll
        

# Estimate the expected score of the optimal strategy by simulation.
def average(n, trials=100000):
    total = 0
    for _ in range(trials):
        total += play_game(n)
    return total / trials


# Play one game with custom thresholds, used from last to first.
def play_game2(thresholds):
    n = len(thresholds)
    for i in range(n):
        roll = roll_dice()
        if roll >= thresholds[n-i-1]:
            return roll
    return roll_dice()


# Estimate the expected score of a custom strategy by simulation.
def average2(thresholds, trials=100000):
    total = 0
    for _ in range(trials):
        total += play_game2(thresholds)
    return total / trials

if __name__ == "__main__":
    print("Optimal expected value (theory):", best_value(3)[-1])
    print("Optimal strategy (simulation):", average(3))
    print("Comparing strategies:")
    for s in [[7, 7], [6, 6], [5, 5], [3.5, 4.25]]:
        print(s, average2(s))