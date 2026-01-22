import numpy as np
from typing import Dict, List, Tuple, Optional, Callable
import heapq
import matplotlib.pyplot as plt
import networkx as nx

class TrafficGraph:
    """
    A class to represent a traffic network as a graph.
    Nodes are intersections, edges are roads with congestion-dependent travel time.
    """
    
    def __init__(self):
        """Initialize an empty graph."""
        self.nodes = set()
        self.edges = {}  # (u, v) -> {'cost_func': func, 'flow': 0}
        self.adjacency = {}  #{ node , list ( { neighbor, edge_data_key} ) }
        self.od_pairs = {}  # (origin, destination) -> demand
    

        def clear_all(self):
        """Remove all nodes, edges and OD pairs - full reset"""
        self.nodes = set()
        self.edges = {}
        self.adjacency = {}
        self.od_pairs = {}
        print("Network fully cleared.")

    def remove_node(self, node: str) -> bool:
        """
        Remove a node and all edges connected to/from it.
        Returns True if node was removed, False if it didn't exist.
        """
        if node not in self.nodes:
            return False
        
        # Remove from adjacency (outgoing edges)
        if node in self.adjacency:
            for neighbor, edge_key in self.adjacency[node]:
                if edge_key in self.edges:
                    del self.edges[edge_key]
            del self.adjacency[node]
        
        # Remove incoming edges
        for other_node in list(self.adjacency.keys()):
            self.adjacency[other_node] = [
                (n, k) for n, k in self.adjacency[other_node]
                if n != node
            ]
            # Also clean up edges dict
            edge_key = (other_node, node)
            if edge_key in self.edges:
                del self.edges[edge_key]
        
        # Remove node itself
        self.nodes.remove(node)
        
        # Clean up any OD pairs involving this node
        to_remove = []
        for (o, d) in list(self.od_pairs.keys()):
            if o == node or d == node:
                to_remove.append((o, d))
        for pair in to_remove:
            del self.od_pairs[pair]
        
        return True

    def remove_edge(self, u: str, v: str) -> bool:
        """Remove a directed edge u → v. Returns True if removed."""
        edge_key = (u, v)
        if edge_key not in self.edges:
            return False
        
        del self.edges[edge_key]
        
        # Clean adjacency
        if u in self.adjacency:
            self.adjacency[u] = [
                (n, k) for n, k in self.adjacency[u]
                if k != edge_key
            ]
        
        return True

    def list_edges(self) -> list:
        """Return list of all directed edges as strings 'u → v'"""
        return [f"{u} → {v}" for u, v in self.edges.keys()]
    def add_node(self, node: str):
        """Add a node to the graph."""
        self.nodes.add(node)
        if node not in self.adjacency:
            self.adjacency[node] = []
    
    def add_edge(self, u: str, v: str, cost_func: Callable[[float], float]):
        """
        Add a directed edge from u to v with a cost function.
        cost_func(flow) returns travel time given flow on that edge.
        """
        self.add_node(u)
        self.add_node(v)
        
        edge_key = (u, v)
        self.edges[edge_key] = {
            'cost_func': cost_func,
            'flow': 0.0,
            'key': edge_key
        }
        
        self.adjacency[u].append((v, edge_key))
        
        # Ensure v is in adjacency for reverse lookups if needed
        if v not in self.adjacency:
            self.adjacency[v] = []
    
    def add_bidirectional_edge(self, u: str, v: str, cost_func: Callable[[float], float]):
        """Add edges in both directions."""
        self.add_edge(u, v, cost_func)
        self.add_edge(v, u, cost_func)
    
    def add_od_demand(self, origin: str, destination: str, demand: float):
        """Add origin-destination pair with demand (vehicles per hour)."""
        if (origin, destination) in self.od_pairs:
            self.od_pairs[(origin, destination)] += demand
        else:
            self.od_pairs[(origin, destination)] = demand
    
    def reset_flows(self):
        """Reset all edge flows to zero."""
        for edge_key in self.edges:
            self.edges[edge_key]['flow'] = 0.0
    
    def compute_edge_cost(self, u: str, v: str) -> float:
        """Compute current travel time on edge (u, v)."""
        edge_key = (u, v)
        if edge_key not in self.edges:
            raise ValueError(f"Edge {u}->{v} does not exist")
        
        edge_data = self.edges[edge_key]
        return edge_data['cost_func'](edge_data['flow'])
    
    def compute_path_cost(self, path: List[str]) -> float:
        """Compute total travel time for a given path."""
        total_cost = 0.0
        for i in range(len(path) - 1):
            total_cost += self.compute_edge_cost(path[i], path[i + 1])
        return total_cost
    
    def find_shortest_path(self, origin: str, destination: str) -> Tuple[List[str], float]:
        """
        Find shortest path using Dijkstra's algorithm based on current edge costs.
        Returns (path, travel_time).
        """
        # Initialize distances
        dist = {node: float('inf') for node in self.nodes}
        dist[origin] = 0.0
        prev = {node: None for node in self.nodes}
        
        # Priority queue
        pq = [(0.0, origin)]
        
        while pq:
            current_dist, u = heapq.heappop(pq)
            
            # If we reached destination
            if u == destination:
                break
                
            # If we found a better path already, skip
            if current_dist > dist[u]:
                continue
            
            # Explore neighbors
            for v, edge_key in self.adjacency[u]:
                if edge_key not in self.edges:
                    continue
                    
                edge_data = self.edges[edge_key]
                # Cost based on current flow
                edge_cost = edge_data['cost_func'](edge_data['flow'])
                new_dist = current_dist + edge_cost
                
                if new_dist < dist[v]:
                    dist[v] = new_dist
                    prev[v] = u
                    heapq.heappush(pq, (new_dist, v))
        
        # Reconstruct path
        if dist[destination] == float('inf'):
            return [], float('inf')
        
        path = []
        node = destination
        while node is not None:
            path.append(node)
            node = prev[node]
        path.reverse()
        
        return path, dist[destination]
    
    def find_all_paths(self, origin: str, destination: str, max_paths: int = 10) -> List[List[str]]:
        """
        Find all simple paths between origin and destination (DFS-based).
        Useful for equilibrium computation.
        """
        def dfs(current, target, visited, current_path, all_paths):
            if current == target:
                all_paths.append(current_path.copy())
                return
            
            visited.add(current)
            
            for neighbor, edge_key in self.adjacency[current]:
                if neighbor not in visited and edge_key in self.edges:
                    current_path.append(neighbor)
                    dfs(neighbor, target, visited, current_path, all_paths)
                    current_path.pop()
            
            visited.remove(current)
        
        all_paths = []
        dfs(origin, destination, set(), [origin], all_paths)
        
        # Limit to max_paths if too many
        if len(all_paths) > max_paths:
            # Sort by current path cost and take shortest ones
            path_costs = [(self.compute_path_cost(path), path) for path in all_paths]
            path_costs.sort(key=lambda x: x[0])
            all_paths = [path for _, path in path_costs[:max_paths]]
        
        return all_paths
    
    def compute_user_equilibrium(self, max_iterations: int = 99999, tolerance: float = 1e-6):
        """
        Compute User Equilibrium (UE) using Method of Successive Averages (MSA).
        
        Wardrop's principle: At equilibrium, all used paths between an OD pair 
        have equal travel time, and no unused path has lower travel time.
        """
        print("Computing User Equilibrium...")
        
        # Reset flows
        self.reset_flows()
        
        # Find all OD pairs and their paths
        od_paths = {}  # (origin, dest) -> list of paths
        path_flows = {}  # path_id -> flow
        
        # Find paths for each OD pair
        for (origin, dest), demand in self.od_pairs.items():
            paths = self.find_all_paths(origin, dest)
            if not paths:
                print(f"Warning: No path found from {origin} to {dest}")
                continue
            
            od_paths[(origin, dest)] = paths
            # Initialize with equal flow on all paths
            for i, path in enumerate(paths):
                path_id = (origin, dest, i)
                path_flows[path_id] = demand / len(paths)
        
        # MSA iterations
        for iteration in range(max_iterations):
            # Step 1: Update edge flows from path flows
            self.reset_flows()
            
            for (origin, dest, i), flow in path_flows.items():
                path = od_paths[(origin, dest)][i]
                for j in range(len(path) - 1):
                    u, v = path[j], path[j + 1]
                    edge_key = (u, v)
                    self.edges[edge_key]['flow'] += flow
            
            # Step 2: Find shortest path for each OD pair
            shortest_path_flows = {}
            total_demand_moved = 0
            
            for (origin, dest), demand in self.od_pairs.items():
                if (origin, dest) not in od_paths:
                    continue
                    
                # Find shortest path with current costs
                shortest_path, shortest_time = self.find_shortest_path(origin, dest)
                
                if not shortest_path:
                    continue
                
                # Create path ID for shortest path
                path_found = False
                for i, path in enumerate(od_paths[(origin, dest)]):
                    if path == shortest_path:
                        shortest_path_id = (origin, dest, i)
                        path_found = True
                        break
                
                # If new shortest path not in our list, add it
                if not path_found:
                    od_paths[(origin, dest)].append(shortest_path)
                    i = len(od_paths[(origin, dest)]) - 1
                    shortest_path_id = (origin, dest, i)
                    path_flows[shortest_path_id] = 0.0
                
                shortest_path_flows[shortest_path_id] = demand
                total_demand_moved += demand
            
            # Step 3: Update path flows using MSA
            step_size = 1.0 / (iteration + 2)  # Decreasing step size
            
            for path_id in list(path_flows.keys()):
                od_pair = (path_id[0], path_id[1])
                demand = self.od_pairs[od_pair]
                
                # Current flow on this path
                current_flow = path_flows[path_id]
                
                # Target flow: all flow goes to shortest path in auxiliary solution
                if path_id in shortest_path_flows:
                    target_flow = demand
                else:
                    target_flow = 0.0
                
                # Update flow
                path_flows[path_id] = current_flow + step_size * (target_flow - current_flow)
            
            # Check convergence (optional - monitor max change)
            if iteration % 100 == 0:
                # Compute average travel time for each OD pair
                total_system_cost = 0.0
                for (origin, dest), demand in self.od_pairs.items():
                    if (origin, dest) in od_paths:
                        path_times = []
                        for i, path in enumerate(od_paths[(origin, dest)]):
                            path_id = (origin, dest, i)
                            if path_flows[path_id] > 0:
                                path_times.append(self.compute_path_cost(path))
                        
                        if path_times:
                            # All used paths should have similar times at equilibrium
                            total_system_cost += np.mean(path_times) * demand
                
                print(f"Iteration {iteration}: Total system cost = {total_system_cost:.2f}")
        
        # Final update of edge flows
        self.reset_flows()
        for (origin, dest, i), flow in path_flows.items():
            if flow > 0:
                path = od_paths[(origin, dest)][i]
                for j in range(len(path) - 1):
                    u, v = path[j], path[j + 1]
                    edge_key = (u, v)
                    self.edges[edge_key]['flow'] += flow
        
        print("Equilibrium computation complete.")
        return od_paths, path_flows
    
    def get_total_system_cost(self) -> float:
        """Compute total system cost (sum of travel_time * flow for all edges)."""
        total_cost = 0.0
        for edge_key, edge_data in self.edges.items():
            flow = edge_data['flow']
            if flow > 0:
                cost = edge_data['cost_func'](flow)
                total_cost += cost * flow
        return total_cost
    
    def get_average_travel_time(self) -> float:
        """Compute average travel time across all vehicles."""
        total_demand = sum(self.od_pairs.values())
        if total_demand == 0:
            return 0.0
        return self.get_total_system_cost() / total_demand
    
    def visualize(self, title: str = "Traffic Network"):
        """Visualize the graph with edge flows affecting appearance."""
        G = nx.DiGraph()
        
        # Add nodes and edges
        for node in self.nodes:
            G.add_node(node)
        
        for (u, v), edge_data in self.edges.items():
            flow = edge_data['flow']
            cost = edge_data['cost_func'](flow)
            G.add_edge(u, v, flow=flow, cost=cost)
        
        pos = nx.spring_layout(G, seed=42)
        
        # 1. Node appearance
        nx.draw_networkx_nodes(G, pos, node_color='lightblue', 
                            node_size=500, alpha=0.8)
        
        # 2. Edge width proportional to flow
        max_flow = max([G[u][v]['flow'] for u, v in G.edges()]) if G.edges() else 1
        edge_widths = []
        edge_colors = []
        
        for u, v in G.edges():
            flow = G[u][v]['flow']
            # Width: 1 to 5 based on flow
            width = 1 + 4 * (flow / max_flow) if max_flow > 0 else 1
            edge_widths.append(width)
            
            # Color: blue (low) → red (high)
            norm_flow = flow / max_flow if max_flow > 0 else 0
            color = plt.cm.RdYlBu_r(norm_flow)  # Red for high flow, blue for low
            edge_colors.append(color)
        
        # Draw edges with varying width and color
        nx.draw_networkx_edges(
            G, pos, 
            width=edge_widths, 
            edge_color=edge_colors,
            arrows=True,
            connectionstyle='arc3,rad=0.1',
            arrowstyle='-|>',
            arrowsize=10 + max_flow/100  # Arrow size also scales
        )
        
        # 3. Edge labels with flow-dependent formatting
        edge_labels = {}
        for u, v in G.edges():
            flow = G[u][v]['flow']
            cost = G[u][v]['cost']
            
            # Font size: 6 to 14 based on flow
            font_size = 6 + 8 * (flow / max_flow) if max_flow > 0 else 8
            
            # Font weight: bold for high traffic
            font_weight = 'bold' if flow > 0.7 * max_flow else 'normal'
            
            # Font color: dark for visibility
            font_color = 'darkred' if flow > 0.8 * max_flow else 'black'
            
            # Create label
            label = f"{cost:.1f}\n({flow:.0f})"
            edge_labels[(u, v)] = label
            
            # Draw this edge label with custom properties
            nx.draw_networkx_edge_labels(
                G, pos,
                edge_labels={(u, v): label},
                font_size=font_size,
                font_weight=font_weight,
                font_color=font_color,
                bbox=dict(
                    boxstyle="round,pad=0.3",
                    facecolor="white",
                    edgecolor="lightgray",
                    alpha=0.7
                )
            )
        
        # 4. Node labels
        nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold')
        
        # 5. Add a colorbar legend for flow
        if G.edges():
            sm = plt.cm.ScalarMappable(cmap=plt.cm.RdYlBu_r, 
                                    norm=plt.Normalize(vmin=0, vmax=max_flow))
            sm.set_array([])
            cbar = plt.colorbar(sm, ax=plt.gca(), shrink=0.7)
            cbar.set_label('Traffic Flow (vehicles/hour)')
        
        plt.title(title, fontsize=14, fontweight='bold')
        plt.axis('off')
        plt.tight_layout()
        plt.show()

# Example cost functions for edges
def linear_cost_func(a: float, b: float) -> Callable[[float], float]:
    """Create a linear cost function: t = a + b * flow"""
    return lambda flow: a + b * flow
#Linear cost function is a fuction where travel time t increases linearly with flow. it starts with a constant time a and increases by b for each unit of flow. In our example, we use it to model roads where travel time increases as more vehicles use the road. meaning for example for every 100 vehicles added to the road, travel time increases by 1 minute. Like a normal road where more traffic means more congestion and longer travel times.


def constant_cost_func(c: float) -> Callable[[float], float]:
    """Create a constant cost function: t = c"""
    return lambda flow: c
#Constant cost function is a function where travel time t remains constant regardless of the flow. It means that no matter how many vehicles use the road, the travel time does not change. In our example, we use it to model roads with fixed travel times, such as highways with no congestion. For instance, a road that always takes 10 minutes to traverse, regardless of traffic conditions. Like a highway where travel time is unaffected by the number of vehicles.

# Create the classic Braess network
def create_braess_network(with_shortcut: bool = False):
    """
    Create the classic Braess network.
    
    Start -> A -> End (via top route)
    Start -> B -> End (via bottom route)
    With shortcut: A -> B (the problematic link)
    """
    graph = TrafficGraph()
    
    # Add nodes
    nodes = ["Start", "A", "B", "End"]
    for node in nodes:
        graph.add_node(node)
    
    # Add edges with linear cost functions
    # t = a + b * flow
    # Classic Braess setup:
    # Start->A: t = flow/100
    # Start->B: t = 45 (constant)
    # A->End: t = 45 (constant)
    # B->End: t = flow/100
    # Shortcut A->B: t = 0 (or very small)
    
    # From Start
    graph.add_edge("Start", "A", linear_cost_func(0, 1/100))  # t = flow/100
    graph.add_edge("Start", "B", constant_cost_func(45))      # t = 45

    # To End
    graph.add_edge("A", "End", constant_cost_func(45))        # t = 45
    graph.add_edge("B", "End", linear_cost_func(0, 1/100))    # t = flow/100
    
    # The Braess shortcut (if enabled)
    if with_shortcut:
        graph.add_edge("A", "B", constant_cost_func(0))       # t = 0 (free road)
    
    # Add OD pair: 4000 vehicles from Start to End
    graph.add_od_demand("Start", "End", 3997)
    
    return graph


# Test the class
if __name__ == "__main__":
    print("=== Testing TrafficGraph Class ===")
    
    # Test 1: Basic graph
    print("\n1. Creating basic graph...")
    graph = TrafficGraph()
    graph.add_edge("A", "B", linear_cost_func(10, 0.01))
    graph.add_edge("B", "C", linear_cost_func(15, 0.02))
    graph.add_od_demand("A", "C", 100)
    
    # Test shortest path
    path, cost = graph.find_shortest_path("A", "C")
    print(f"Shortest path: {path}, cost: {cost}")
    
    # Test 2: Braess network without shortcut
    print("\n2. Braess network WITHOUT shortcut:")
    graph1 = create_braess_network(with_shortcut=False)
    od_paths1, path_flows1 = graph1.compute_user_equilibrium(max_iterations=500)
    cost1 = graph1.get_total_system_cost()
    avg_time1 = graph1.get_average_travel_time()
    print(f"Total system cost: {cost1:.2f}")
    print(f"Average travel time: {avg_time1:.2f}")
    
    # Test 3: Braess network with shortcut
    print("\n3. Braess network WITH shortcut:")
    graph2 = create_braess_network(with_shortcut=True)
    od_paths2, path_flows2 = graph2.compute_user_equilibrium(max_iterations=500)
    cost2 = graph2.get_total_system_cost()
    avg_time2 = graph2.get_average_travel_time()
    print(f"Total system cost: {cost2:.2f}")
    print(f"Average travel time: {avg_time2:.2f}")
    
    # Show Braess's paradox
    print("\n=== Braess's Paradox Demo ===")
    print(f"Without shortcut: Avg time = {avg_time1:.2f}")
    print(f"With shortcut:    Avg time = {avg_time2:.2f}")
    print(f"Paradox occurs: {avg_time2 > avg_time1}")
    # Visualize the networks
    graph1.visualize("Braess Network WITHOUT Shortcut")
    graph2.visualize("Braess Network WITH Shortcut (Paradox!)")