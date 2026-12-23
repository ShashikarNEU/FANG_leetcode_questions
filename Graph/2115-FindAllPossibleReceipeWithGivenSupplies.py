# Logic
# create adj_list from recipes and ing
# then do topo sort(dfs or kahns)
# if node in recipes when you are removing it add it to result
# and check if the node is in supplies during recursion in dfs, return True if it is not if a node is not in recipes and supplies then, return false 
# time complexity : O(V+E)
# space complexity : O(V+E)

# TRAP
# i will write - if node not in supplies return False but node can be a recipe also. its wrong
# so, we should check if its not in supplies and recipes

# VIDEO - https://www.youtube.com/watch?v=AQrsAc3EcyQ

from collections import defaultdict
class Solution:
    def findAllRecipes(self, recipes: list[str], ingredients: list[list[str]], supplies: list[str]) -> list[str]:
        adj_list = defaultdict(list)
        for recipe, ingredient in zip(recipes, ingredients):
            for ing in ingredient:
                adj_list[recipe].append(ing)
        
        visited = set()
        cycle = set()
        supplies = set(supplies)
        recipes = set(recipes)
        res = []

        def dfs(node):
            if node in supplies:
                return True
            # node not in supplies and node not in reciepes
            if node not in adj_list:
                return False
            if node in cycle:
                return False
            if node in visited:
                return True
            
            cycle.add(node)
            
            if node in adj_list:
                neighbours = adj_list[node]
                for neighbour in neighbours:
                    if not dfs(neighbour):
                        return False
            
            cycle.remove(node)
            visited.add(node)
            if node in recipes:
                res.append(node)

            return True
        
        for recipe in recipes:
            dfs(recipe)
        
        return res