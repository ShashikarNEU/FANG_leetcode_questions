from collections import defaultdict
from typing import List

# Good Question
# We use same pattern as lc 3607 - but this is one step higher in terms of diffcultly
# First, since we have to return [name, ...emails] arr
# have a hashMap of email -> name (since email is unique)
# convert emails to vertex(numbers) and numbers to emails (use 2 hashTables for this) (instead of this, you can dict for parents and rank)
# Do DSU. Take union(first email, all other emails)
# Then apply pattern -> use a hashTable[root], we find root by using find(node)
# numbers of entries in the hashTable reflect the connected components
# iterate the hashTable and form ther res (you know how!!)

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        # HashMap of emails(unique), names
        EmailNameMap = defaultdict(str)
        for account in accounts:
            name = account[0]
            for email in account[1:]:
                if name not in EmailNameMap[email]:
                    EmailNameMap[email]= name
        
        # Map vertex numbers to emails
        # Have a hashMap here also to map email to numbers
        # Have a array to map number to emails
        Emails = EmailNameMap.keys()
        EmailVertexNodes = defaultdict(int)
        count = 0
        VertexEmail = defaultdict(str)
        for email in Emails:
            if email not in EmailVertexNodes:
                EmailVertexNodes[email] = count
                VertexEmail[count] = email
                count+=1

        n = len(EmailVertexNodes)

        # DSU
        parent = [i for i in range(n)]
        rank = [1]*(n)

        def find(n):
            res = n
            while parent[res] != res:
                parent[res] = parent[parent[res]]
                res = parent[res]
            
            return res
        
        def union(n1,n2):
            p1 = find(n1)
            p2 = find(n2)

            if p1 == p2:
                return 0
            
            if rank[p1] > rank[p2]:
                parent[p2] = p1
                rank[p1]+=rank[p2]
            else:
                parent[p1] = p2
                rank[p2]+=rank[p1]
            
            return 1
        
        for account in accounts:
            if len(account) <= 2:
                continue
            emailFirst = EmailVertexNodes[account[1]]
            for i in range(2,len(account)):
                emailSecond = EmailVertexNodes[account[i]]
                union(emailFirst, emailSecond)
        
        parentHashMap = defaultdict(list)
        for i in range(n):
            root = find(i)
            parentHashMap[root].append(i)
        
        res = []
        for root, nodes in parentHashMap.items():
            Email_parent = VertexEmail[root]
            name = EmailNameMap[Email_parent]
            email_res = []
            for node in nodes:
                Email_node = VertexEmail[node]
                email_res.append(Email_node)
            email_res.sort()
            res.append([name] + email_res)
        
        return res

# =====================================================================
# LC 721 - Accounts Merge (DSU)
# =====================================================================
#
# DO 3607 POWER GRID MAINTENANCE FIRST
#   It's the same pattern but a bit easier. Nodes are ints and edges are
#   given, so you only practice "DSU, then group nodes by root into a
#   sorted structure". 721 adds two things on top: you build the edges
#   yourself from string emails, and you attach a name to each group.
#
#   3607 station                  -> 721 email
#   3607 given connections        -> 721 edges you build from each account
#   3607 power grid (component)   -> 721 one real person
#   3607 sorted stations per root -> 721 sorted emails per root
#
# IDEA
#   Every email is a node. All emails in one account belong to the same
#   person, so connect them. If an email shows up in two accounts, it
#   joins those accounts. After all unions, each connected component is
#   one person.
#
# ALGORITHM
#   1. Email -> name map
#      Loop over every account and store email -> name.
#      The keys are also your list of UNIQUE emails (needed in step 5).
#
#   2. Build edges
#      In each account, link email[j] with email[j+1].
#      A chain is enough to connect the whole account.
#      (Linking every email to the first one also works.)
#
#   3. DSU setup
#      Each email is its own parent, size 1.
#      find(x)     : walk up to the root, compress the path on the way
#      union(a, b) : find both roots. Same root -> stop.
#                    Else attach smaller tree under bigger, add sizes.
#
#   4. Union all edges
#
#   5. Hashmap of connected components (key = parent/root)
#      ConnectedComHashMap = { root : sorted list of emails in that component }
#      For each UNIQUE email, find its root and add the email to
#      ConnectedComHashMap[root].
#
#   6. Build answer
#      For each root: name = emailToName[root]
#      Output [name] + sorted(emails)
#
# TRAPS
#   - Duplicate emails: if you loop over raw accounts when grouping, a
#     shared email gets added once per account. Loop over unique emails.
#   - [name] + SortedList: Python calls SortedList.__radd__, which sorts
#     the name in with the emails. Use list(nodes) or a plain list.
#   - Accounts with one email: they have no edges but are still in the
#     map, so they come out as their own group. No special case needed.
#   - Name lookup by root works because merged accounts always share
#     the same name (given by the problem).
#
# COMPLEXITY (N = total emails)
#   DSU   : ~O(N)
#   Sort  : O(N log N) overall
#   Space : O(N)
# =====================================================================


# Easier Method(Other Attempt)
class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        # We need to get the name for the parent for each connected component, we do this by creating a hashmap(you can do this later but i am doing it here so that i can use it as list of emails)
        EmailNameHashMap = defaultdict(str)
        for i in range(len(accounts)):
            for j in range(1,len(accounts[i])):
                EmailNameHashMap[accounts[i][j]] = accounts[i][0]

        # Creating the edges for DSU
        edges = []
        for i in range(len(accounts)):
            for j in range(1,len(accounts[i])-1):
                edges.append([accounts[i][j],accounts[i][j+1]])
        
        # Parents dict
        parents = defaultdict(str)
        rank = defaultdict(int)

        # Put each node parent as itself
        for i in range(len(accounts)):
            for j in range(1,len(accounts[i])):
                parents[accounts[i][j]] = accounts[i][j]
                rank[accounts[i][j]] = 1

        # DSU
        def find(num):
            res = num
            while parents[res] != res:
                parents[res] = parents[parents[res]]
                res = parents[res]
            return res
        
        def union(p1, p2):
            n1 = find(p1)
            n2 = find(p2)

            if n1 == n2:
                return 0

            if rank[n1] >= rank[n2]:
                parents[n2] = n1
                rank[n1]+=rank[n2]
            else:
                parents[n1] = n2
                rank[n2]+=rank[n1]
            
            return 1
        
        for u,v in edges:
            union(u,v)
        
        # Creating a hashmap which shows the connected compponents with its parent. [parent, list(nodes)]
        # pyrefly: ignore[unknown-name]
        ConnectedComHashMap = defaultdict(SortedList)
        for email in EmailNameHashMap.keys():
            root = find(email)
            ConnectedComHashMap[root].add(email)
        
        res = []
        for root, nodes in ConnectedComHashMap.items():
            name = EmailNameHashMap[root]
            res.append([name] + list(nodes))
        
        return res

        

        





        



        

            
        
        
        



