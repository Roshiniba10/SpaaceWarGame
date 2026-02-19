def dfs(jug1,jug2,visited):
    if(jug1,jug2) is visited:
        return False
    visited.add((jug1,jug2))
    print(f"({jug1},{jug2})")
    if jug1==2 or jug2==2:
        print("solution found")
        return True
    return any([
        dfs(4,jug2,visited),dfs(jug1,3,visited),
        dfs(0,jug2,visited),dfs(jug1,0,visited),
        dfs(jug1-min(jug1,3-jug2)  ,  jug2+min(jug1,3-jug2) ,   visited),
        dfs(jug1-min(jug2,4-jug1)  ,  jug2-min(jug2,4-jug1) ,   visited)
    ])
dfs(0,0,set())