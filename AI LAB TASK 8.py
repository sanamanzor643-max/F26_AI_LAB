import re

services = {
    "Library": ["library", "books", "reading"],
    "Registration Office": ["registration", "register", "admission"],
    "Accounts Office": ["accounts", "fee", "payment", "challan"],
    "IT Office": ["wifi", "internet", "computer", "technical"]
}
graph = {
    "Helpdesk": ["Library", "Registration Office"],
    "Library": ["Helpdesk", "Accounts Office"],
    "Registration Office": ["Helpdesk", "IT Office"],
    "Accounts Office": ["Library", "IT Office"],
    "IT Office": ["Registration Office", "Accounts Office"]
}
def bfs(graph, start, goal):
queue = [[start]]
visited = [start]
while queue:
path = queue.pop(0)
current = path[-1]
if current == goal:
return path
for neighbor in graph[current]:
if neighbor not in visited:
visited.append(neighbor)
new_path = path + [neighbor]
queue.append(new_path)
return None

print("WELCOME TO STUDENT CAMPUS GUIDE")

query = input("How can I help you? ")

query = query.lower()

query = re.sub(r"[^a-z0-9\s]", "", query)

words = query.split()

print("Clean Query:", query)
print("Tokens:", words)

found_service = None
for service, keywords in services.items():
for keyword in keywords:
if keyword in words:
found_service = service
break

if found_service:
break
if found_service:
print("Service Found:", found_service)
route = bfs(graph, "Helpdesk", found_service)
if route:
print("Route:", " -> ".join(route))
else:
print("Sorry! I could not understand your query.")
print("Please ask about Library, Registration, Accounts or IT Office.")