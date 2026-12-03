
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Step 1: Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: Create graphs
        groupGraph = defaultdict(list)
        itemGraph = defaultdict(list)

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        # Step 3: Build graphs
        for i in range(n):
            for prev in beforeItems[i]:

                if group[prev] == group[i]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1

                else:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Step 4: Topological sort
        def topoSort(graph, indegree, size):

            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return result if len(result) == size else []

        # Step 5: Sort groups
        groupOrder = topoSort(
            groupGraph, groupIndegree, m
        )

        if not groupOrder:
            return []

        # Step 6: Collect items in each group
        groupItems = defaultdict(list)

        for i in range(n):
            groupItems[group[i]].append(i)

        # Step 7: Sort items inside each group
        answer = []

        for g in groupOrder:

            items = groupItems[g]

            if not items:
                continue

            # Extract the internal item order
            itemSet = set(items)

            graph = defaultdict(list)
            indegree = [0] * n

            for u in items:
                for v in itemGraph[u]:
                    if v in itemSet:
                        graph[u].append(v)
                        indegree[v] += 1

            queue = deque()

            for item in items:
                if indegree[item] == 0:
                    queue.append(item)

            count = 0

            while queue:
                node = queue.popleft()
                answer.append(node)
                count += 1

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if count != len(items):
                return []

        return answer
