def min_orbs(potion, recipes, memo):
    # If we already calculated, return it
    if potion in memo:
        return memo[potion]
    
    # If potion is not in recipes, it must be a base item (cost 0)
    if potion not in recipes:
        memo[potion] = 0
        return 0
    
    best = float('inf')
    for ingredients in recipes[potion]:
        # Base cost = number of ingredients - 1
        cost = len(ingredients) - 1
        valid = True
        for ing in ingredients:
            # If ingredient is also a potion, compute its cost
            if ing in recipes:
                ing_cost = min_orbs(ing, recipes, memo)
                if ing_cost == float('inf'):
                    valid = False
                    break
                cost += ing_cost
            else:
                # Item available for free
                cost += 0
        if valid:
            best = min(best, cost)
    
    memo[potion] = best
    return best

def solve():
    n = int(input().strip())
    recipes = defaultdict(list)
    
    for _ in range(n):
        line = input().strip()
        potion, rhs = line.split('-')
        ingredients = rhs.split('+')
        recipes[potion].append(ingredients)
    
    target = input().strip()
    memo = {}
    ans = min_orbs(target, recipes, memo)
    
    # If potion can't be brewed, print -1
    print(ans if ans != float('inf') else -1)

# Uncomment below line when running locally
# solve()