# make a edge list of TC n2 (edge if it's in the same row or col)
# make do a DSU(Union Find) to find all the components
# create a hash map of components with parent as the key(from DSU), then sum(n-1) where n is the number of nodes in a connected component 
# Same pattern as power grid and account merge
# TC - n2 , SC - n
from collections import defaultdict
class Solution:
    def removeStones(self, stones: list[list[int]]) -> int:
        edges = []
        for i in range(len(stones)):
            for j in range(i+1,len(stones)):
                if stones[i][0] == stones[j][0] or stones[i][1] == stones[j][1]:
                    edges.append([i,j])

        parents = [i for i in range(len(stones))]
        ranks = [1]*len(stones)

        def find(node):
            res = node
            while parents[res] != res:
                parents[res] = parents[parents[res]]
                res = parents[res]
            return res
        
        def union(u, v):
            p1 = find(u)
            p2 = find(v)

            if p1 == p2:
                return 0
            
            if ranks[p1] >= ranks[p2]:
                ranks[p1]+=ranks[p2]
                parents[p2] = p1
            else:
                ranks[p2]+=ranks[p1]
                parents[p1] = p2
            
            return 1
        
        for u,v in edges:
            union(u,v)
        
        hashMap = defaultdict(list)
        for i in range(len(stones)):
            root = find(i)
            hashMap[root].append(i)
        
        res = 0
        for root, values in hashMap.items():
            res += (len(values)-1)
        
        return res

# Usual Follow Up(TC - n, SC - n)
# Create the edge list in one pass - use a hashmap, we can use 2 hashmaps or one hashmap with key as 1r,1c
# and create a edge list when you are creating the hashmap, this is the tricky part, where I fuck up
# we can connect any two nodes if they share a same row or col so, take the first write and use that for creating edge list(TRICKY)
class Solution:
    def removeStones(self, stones: list[list[int]]) -> int:
        edges = []

        rowMap = defaultdict(int)
        colMap = defaultdict(int)

        for i in range(len(stones)):
            row, col = stones[i]

            if row in rowMap:
                edges.append([i, rowMap[row]])
            else:
                rowMap[row] = i

            if col in colMap:
                edges.append([i, colMap[col]])
            else:
                colMap[col] = i

        parents = [i for i in range(len(stones))]
        ranks = [1]*len(stones)

        def find(node):
            res = node
            while parents[res] != res:
                parents[res] = parents[parents[res]]
                res = parents[res]
            return res
        
        def union(u, v):
            p1 = find(u)
            p2 = find(v)

            if p1 == p2:
                return 0
            
            if ranks[p1] >= ranks[p2]:
                ranks[p1]+=ranks[p2]
                parents[p2] = p1
            else:
                ranks[p2]+=ranks[p1]
                parents[p1] = p2
            
            return 1
        
        for u,v in edges:
            union(u,v)
        
        hashMap = defaultdict(list)
        for i in range(len(stones)):
            root = find(i)
            hashMap[root].append(i)
        
        res = 0
        for root, values in hashMap.items():
            res += (len(values)-1)
        
        return res