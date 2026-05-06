import random
# Server Class
class Server:
    def __init__(self, name):
        self.name = name
        self.load = 0   # number of active requests

    def handle_request(self):
        self.load += 1

    def __str__(self):
        return f"{self.name} (Load: {self.load})"

# Load Balancer Algorithms
# 1. Round Robin
class RoundRobin:
    def __init__(self, servers):
        self.servers = servers
        self.index = 0

    def get_server(self):
        server = self.servers[self.index]
        self.index = (self.index + 1) % len(self.servers)
        return server

# 2. Least Connections
class LeastConnections:
    def __init__(self, servers):
        self.servers = servers

    def get_server(self):
        return min(self.servers, key=lambda s: s.load)

# 3. Random Selection
class RandomSelection:
    def __init__(self, servers):
        self.servers = servers

    def get_server(self):
        return random.choice(self.servers)

# Simulation Function
def simulate_requests(algorithm, servers, num_requests):
    print(f"\n--- Simulation using {algorithm.__class__.__name__} ---")

    for i in range(1, num_requests + 1):
        server = algorithm.get_server()
        server.handle_request()
        print(f"Request {i} -> {server.name}")

    print("\nFinal Server Loads:")
    for s in servers:
        print(s)

# Main Execution
# Create servers
servers = [Server("S1"), Server("S2"), Server("S3")]

# Choose algorithm
rr = RoundRobin(servers)
lc = LeastConnections(servers)
rand_algo = RandomSelection(servers)

# Run simulations
simulate_requests(rr, servers, 10)

# Reset loads
for s in servers:
    s.load = 0

simulate_requests(lc, servers, 10)

# Reset loads
for s in servers:
    s.load = 0

simulate_requests(rand_algo, servers, 10)