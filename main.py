def dfs (adm, node_label):
    visited = []
    dfs_lst = []
    dfs_lst.append(node_label)
    visited.append(node_label)
    while visited:
        node_visited = visited.pop()
        for index in range(len(adm[node_visited])):
            if adm[node_visited][index] == 1 and index not in dfs_lst:
                dfs_lst.append(index)
                visited.append(index)
    return dfs_lst
    
print (dfs([[0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 0]], 1) )
print (dfs([[0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 0]], 3))
print (dfs([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], 3))