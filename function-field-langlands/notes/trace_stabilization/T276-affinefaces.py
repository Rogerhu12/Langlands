"""E6,E7 affine diagrams. Node 0 is negative highest root."""
from itertools import combinations

def components(nodes, adjacency):
    unseen = set(nodes)
    while unseen:
        connected = {min(unseen)}
        while True:
            bigger = connected | (set().union(*(adjacency[i] for i in connected)) & unseen)
            if bigger == connected:
                break
            connected = bigger
        unseen -= connected
        yield frozenset(connected)

def typ(nodes,adj):
    forks = [i for i in nodes if len(adj[i] & nodes)==3]
    if not forks:
        return "A%d" % len(nodes)
    sizes = sorted(map(len, components(nodes - {forks[0]},adj)))
    return ("D" if sizes[1] == 1 else "E") + str(len(nodes))

for r,extra,cycles in [
    (6,(0,2),[(0,1,6),(2,3,5),(4,)]),
    (7,(0,1),[(0,7),(1,6),(3,5),(2,),(4,)])]:
    adj = {i:set() for i in range(r+1)}
    edges = [(1,3),(2,4)]+[(i,i+1) for i in range(3,r)]+[extra]
    for x,y in edges:
        adj[x].add(y)
        adj[y].add(x)
    proj = {v:c[(j+1)%len(c)] for c in cycles for j,v in enumerate(c)}
    assert all(set(map(proj.get,adj[i]))==adj[proj[i]] for i in adj)
    for k in range(1,len(cycles)+1):
        for choice in combinations(cycles,k):
            Y = set(sum(choice,()))
            parts = sorted(typ(C,adj) for C in components(set(adj)-Y,adj))
            if any(t not in ('A1','A2','A3','A4') for t in parts):
                print("E%d"%r,sorted(Y),parts)

