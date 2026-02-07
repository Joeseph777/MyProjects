import datetime
import math
import numpy as np
from typing import Dict, List, Tuple, Optional, Callable, Set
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
        self.adjacency = {}  # node -> list of (neighbor, edge_data_key)
        self.od_pairs = {}  # (origin, destination) -> demand
        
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
    
    def find_all_simple_paths(self, origin: str, destination: str) -> List[List[str]]:
        """
        Find ALL simple paths (no repeated nodes) between origin and destination.
        Uses DFS and returns all possible paths.
        """
        def dfs(current: str, target: str, visited: Set[str], 
                current_path: List[str], all_paths: List[List[str]]):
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
        return all_paths
    
    def find_all_paths(self, origin: str, destination: str, max_paths: int = 20) -> List[List[str]]:
        """
        Find up to max_paths simple paths, sorted by current cost.
        Useful for initializing MSA.
        """
        all_paths = self.find_all_simple_paths(origin, destination)
        
        # Sort by current path cost
        if all_paths:
            path_costs = [(self.compute_path_cost(path), path) for path in all_paths]
            path_costs.sort(key=lambda x: x[0])
            all_paths = [path for _, path in path_costs[:max_paths]]
        
        return all_paths
    
    def compute_user_equilibrium_fixed(self, max_iterations: int = 2000, tolerance: float = 1e-4):
        """
        FIXED implementation of User Equilibrium using Method of Successive Averages (MSA).
        
        Key improvements:
        1. Proper flow conservation checking
        2. Dynamic path discovery
        3. Convergence checking
        4. No double-counting of flows
        """
        print("Computing User Equilibrium (Fixed MSA)...")
        
        # Initialize data structures
        od_paths = {}  # (origin, dest) -> list of paths
        path_flows = {}  # path_id -> flow
        
        # Initialize with ALL possible paths for each OD pair
        for (origin, dest), demand in self.od_pairs.items():
            paths = self.find_all_paths(origin, dest, max_paths=20)
            if not paths:
                print(f"Warning: No path found from {origin} to {dest}")
                continue
            
            od_paths[(origin, dest)] = paths
            # Initialize with equal flow on all paths
            for i, path in enumerate(paths):
                path_id = (origin, dest, i)
                path_flows[path_id] = demand / len(paths)
        
        prev_system_cost = float('inf')
        
        # Main MSA loop
        for iteration in range(max_iterations):
            # Step 1: Reset and compute edge flows from current path flows
            self.reset_flows()
            
            for path_id, flow in path_flows.items():
                if flow > 0:
                    origin, dest, i = path_id
                    path = od_paths[(origin, dest)][i]
                    for j in range(len(path) - 1):
                        u, v = path[j], path[j + 1]
                        self.edges[(u, v)]['flow'] += flow
            
            # Step 2: Find shortest paths with current congestion
            shortest_paths_map = {}  # (origin, dest) -> shortest path
            
            for (origin, dest) in od_paths.keys():
                shortest_path, _ = self.find_shortest_path(origin, dest)
                if shortest_path:
                    shortest_paths_map[(origin, dest)] = shortest_path
                    
                    # Check if this is a new path we haven't seen before
                    if shortest_path not in od_paths[(origin, dest)]:
                        print(f"Iteration {iteration}: Discovered new path {shortest_path}")
                        od_paths[(origin, dest)].append(shortest_path)
                        new_id = (origin, dest, len(od_paths[(origin, dest)]) - 1)
                        path_flows[new_id] = 0.0  # Start with zero flow
            
            # Step 3: MSA update - move flow toward shortest paths
            step_size = 1.0 / (iteration + 2)  # Decreasing step size
            
            # Update each OD pair separately
            for (origin, dest) in od_paths.keys():
                if (origin, dest) not in shortest_paths_map:
                    continue
                    
                current_shortest = shortest_paths_map[(origin, dest)]
                demand = self.od_pairs[(origin, dest)]
                
                # Update each path for this OD pair
                for i, path in enumerate(od_paths[(origin, dest)]):
                    path_id = (origin, dest, i)
                    current_flow = path_flows.get(path_id, 0.0)
                    
                    # Target flow: all to shortest path, none to others
                    target_flow = demand if path == current_shortest else 0.0
                    
                    # MSA update formula
                    path_flows[path_id] = current_flow + step_size * (target_flow - current_flow)
            
            # Step 4: Check convergence
            current_system_cost = self.get_total_system_cost()
            
            if iteration % 100 == 0:
                # Also check path time equality
                max_time_diff = 0.0
                for (origin, dest) in od_paths.keys():
                    path_times = []
                    for i, path in enumerate(od_paths[(origin, dest)]):
                        if path_flows.get((origin, dest, i), 0) > 1e-6:
                            path_times.append(self.compute_path_cost(path))
                    if len(path_times) > 1:
                        max_time_diff = max(max_time_diff, max(path_times) - min(path_times))
                
                print(f"Iter {iteration}: Cost={current_system_cost:.2f}, "
                      f"Step={step_size:.4f}, Max time diff={max_time_diff:.2f}")
            
            # Convergence check
            if iteration > 50 and abs(current_system_cost - prev_system_cost) < tolerance:
                print(f"\nConverged after {iteration} iterations!")
                break
            
            prev_system_cost = current_system_cost
        
        # Final update of edge flows
        self.reset_flows()
        for path_id, flow in path_flows.items():
            if flow > 1e-6:  # Ignore negligible flows
                origin, dest, i = path_id
                path = od_paths[(origin, dest)][i]
                for j in range(len(path) - 1):
                    u, v = path[j], path[j + 1]
                    self.edges[(u, v)]['flow'] += flow
        
        print("Equilibrium computation complete.")
        return od_paths, path_flows
    
    def compute_user_equilibrium(self, max_iterations: int = 2000, tolerance: float = 1e-4):
        """Alias for the fixed method for backward compatibility."""
        return self.compute_user_equilibrium_fixed(max_iterations, tolerance)
    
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
    
    def visualize(self, title: str = "Traffic Network", ax: Optional[plt.Axes] = None,show_labels: bool = True,log_file: str = None):
        """
        Visualize the graph with edge flows affecting appearance.
        
        Parameters:
        -----------
        title : str
            Title for the plot
        ax : matplotlib.axes.Axes, optional
            Axes to plot on. If None, creates a new figure.
        show_labels : bool
            Whether to show edge labels with cost and flow.
        log_file : str, optional
            If provided, logs visualization details to this file.
        """
        if ax is None:
            fig, ax = plt.subplots(figsize=(10, 8))
            standalone_figure = True
        else:
            standalone_figure = False
        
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
                              node_size=500, alpha=0.8, ax=ax)
        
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
            connectionstyle='arc3,rad=0.3',
            arrowstyle='-|>',
            arrowsize=15 + 2 * math.log1p(max_flow/1000),
            ax=ax
        )
        
        if show_labels:
            edge_labels = {}
            for u, v in G.edges():
                    flow = G[u][v]['flow']
                    cost = G[u][v]['cost']
                    label = f"{cost:.1f}\n({flow:.0f})"
                    edge_labels[(u, v)] = label
            nx.draw_networkx_edge_labels(
                    G, pos,
                    edge_labels=edge_labels,
                    font_size = max(7, min(12, 8 - math.log10(max(1, max_flow)/1000))) ,
                    bbox=dict(boxstyle="round", facecolor="white", alpha=0.7),
                    ax=ax
            )


        # 4. Node labels
        nx.draw_networkx_labels(G, pos, font_size=5, font_weight='bold', ax=ax)
        
        # 5. Add a colorbar legend for flow if standalone figure
        if standalone_figure and G.edges():
            sm = plt.cm.ScalarMappable(cmap=plt.cm.RdYlBu_r, 
                                      norm=plt.Normalize(vmin=0, vmax=max_flow))
            sm.set_array([])
            cbar = plt.colorbar(sm, ax=ax, shrink=0.7)
            cbar.set_label('Traffic Flow (vehicles/hour)')
        
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.axis('off')

        if log_file:
            try:
                with open(log_file, 'w', encoding='utf-8') as f:
                    f.write(f"TRAFFIC NETWORK VISUALIZATION LOG\n")
                    f.write(f"=" * 50 + "\n")
                    f.write(f"Title: {title}\n")
                    f.write(f"Timestamp: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write(f"\nSUMMARY:\n")
                    f.write(f"-" * 30 + "\n")
                    f.write(f"Total vehicles: {sum(self.od_pairs.values()):.0f}\n")
                    f.write(f"Average travel time: {self.get_average_travel_time():.2f} min\n")
                    f.write(f"Total system cost: {self.get_total_system_cost():.1f}\n")
                    f.write(f"\nDETAILED EDGE FLOWS:\n")
                    f.write(f"-" * 30 + "\n")
                    edge_flows_text = self.print_edge_flows(print_to_console=False)
                    f.write(edge_flows_text)
                    
                    # Add OD pair information
                    f.write(f"\nORIGIN-DESTINATION PAIRS:\n")
                    f.write(f"-" * 30 + "\n")
                    for (o, d), demand in self.od_pairs.items():
                        f.write(f"{o} -> {d}: {demand:.0f} vehicles/hour\n")
                    
                print(f"✓ Visualization log saved to: {log_file}")
                
            except Exception as e:
                print(f"⚠️ Could not save log file: {e}")
        
        if standalone_figure:
            plt.tight_layout()
            plt.show()
    
    def print_edge_flows(self,print_to_console: bool = True):
        """Print all edge flows for debugging."""
        Ch=("\n=== EDGE FLOWS ===")
        for (u, v), data in sorted(self.edges.items()):
            flow = data['flow']
            cost = data['cost_func'](flow)
            Ch+="\n" +(f"  {u} -> {v}: {flow:.2f} vehicles, {cost:.2f} min")
        if print_to_console:
            print(Ch)
        else:
            return Ch


# Example cost functions for edges
def linear_cost_func(a: float, b: float) -> Callable[[float], float]:
    """
    Create a linear cost function: t = a + b * flow
    
    Parameters:
    -----------
    a : float
        Free-flow travel time (minutes)
    b : float
        Congestion sensitivity (minutes per vehicle per hour)
    
    Returns:
    --------
    Callable that computes travel time for given flow
    """
    return lambda flow: a + b * flow


def constant_cost_func(c: float) -> Callable[[float], float]:
    """
    Create a constant cost function: t = c
    
    Parameters:
    -----------
    c : float
        Constant travel time (minutes)
    
    Returns:
    --------
    Callable that always returns c regardless of flow
    """
    return lambda flow: c


def piecewise_cost_func(base: float, threshold: float, penalty: float) -> Callable[[float], float]:
    """
    Create a piecewise cost function: 
    t = base if flow <= threshold, else base + penalty*(flow-threshold)
    """
    return lambda flow: base if flow <= threshold else base + penalty * (flow - threshold)


# Create the classic Braess network
def create_braess_network(with_shortcut: bool = False, shortcut_cost: float = 0, demand: float = 4000):
    """
    Create the classic Braess network.
    
    Parameters:
    -----------
    with_shortcut : bool
        Whether to add the A->B shortcut
    shortcut_cost : float
        Travel time on the shortcut (minutes)
    demand : float
        Total vehicles per hour from Start to End
    
    Returns:
    --------
    TrafficGraph instance
    """
    graph = TrafficGraph()
    
    # Add nodes
    nodes = ["Start", "A", "B", "End"]
    for node in nodes:
        graph.add_node(node)
    
    # Classic Braess setup:
    # Start->A: t = flow/100 (congestible)
    # Start->B: t = 45 (constant)
    # A->End: t = 45 (constant)
    # B->End: t = flow/100 (congestible)
    
    # From Start
    graph.add_edge("Start", "A", linear_cost_func(0, 1/100))  # t = flow/100
    graph.add_edge("Start", "B", constant_cost_func(45))      # t = 45
    
    # To End
    graph.add_edge("A", "End", constant_cost_func(45))        # t = 45
    graph.add_edge("B", "End", linear_cost_func(0, 1/100))    # t = flow/100
    
    # The Braess shortcut (if enabled)
    if with_shortcut:
        graph.add_edge("A", "B", constant_cost_func(shortcut_cost))
    
    # Add OD pair
    graph.add_od_demand("Start", "End", demand)
    
    return graph


def create_complex_braess_network():
    """Create a more complex Braess-like network for testing."""
    graph = TrafficGraph()
    
    # Add more nodes
    nodes = ["Start", "A", "B", "C", "D", "End"]
    for node in nodes:
        graph.add_node(node)
    
    # Multiple routes with different characteristics
    graph.add_edge("Start", "A", linear_cost_func(10, 0.02))
    graph.add_edge("Start", "B", constant_cost_func(30))
    graph.add_edge("Start", "C", linear_cost_func(5, 0.01))
    
    graph.add_edge("A", "D", constant_cost_func(20))
    graph.add_edge("B", "D", linear_cost_func(15, 0.015))
    graph.add_edge("C", "D", constant_cost_func(25))
    
    graph.add_edge("D", "End", linear_cost_func(0, 0.03))
    
    # Some cross links
    graph.add_edge("A", "B", constant_cost_func(5))
    graph.add_edge("B", "C", constant_cost_func(8))
    
    graph.add_od_demand("Start", "End", 3000)
    
    return graph


def test_braess_paradox():
    """Test Braess paradox with different shortcut costs."""
    print("=" * 60)
    print("BRAESS PARADOX DEMONSTRATION")
    print("=" * 60)
    
    scenarios = [
        (False, None, "No shortcut"),
        (True, 0, "Free shortcut (0 min)"),
        (True, 10, "Moderate shortcut (10 min)"),
        (True, 30, "Expensive shortcut (30 min)"),
    ]
    
    results = []
    
    for with_shortcut, shortcut_cost, desc in scenarios:
        print(f"\n{'='*40}")
        print(f"Scenario: {desc}")
        print(f"{'='*40}")
        
        if shortcut_cost is not None:
            graph = create_braess_network(with_shortcut=True, shortcut_cost=shortcut_cost)
        else:
            graph = create_braess_network(with_shortcut=False)
        
        # Compute equilibrium
        od_paths, path_flows = graph.compute_user_equilibrium(max_iterations=1000)
        
        # Get results
        avg_time = graph.get_average_travel_time()
        total_cost = graph.get_total_system_cost()
        
        # Count shortcut usage
        shortcut_flow = 0
        if with_shortcut:
            shortcut_flow = graph.edges.get(('A', 'B'), {'flow': 0})['flow']
        
        print(f"\nResults:")
        print(f"  Average travel time: {avg_time:.2f} min")
        print(f"  Total system cost: {total_cost:.2f}")
        if with_shortcut:
            print(f"  Shortcut usage: {shortcut_flow:.0f} vehicles ({shortcut_flow/4000*100:.1f}%)")
        
        results.append({
            'description': desc,
            'avg_time': avg_time,
            'total_cost': total_cost,
            'shortcut_flow': shortcut_flow
        })
        
        # Show edge flows
        graph.print_edge_flows()
    
    # Summary
    print(f"\n{'='*60}")
    print("SUMMARY")
    print(f"{'='*60}")
    
    base_time = results[0]['avg_time']
    
    for result in results:
        time_change = result['avg_time'] - base_time
        change_pct = (time_change / base_time) * 100
        
        print(f"\n{result['description']}:")
        print(f"  Avg time: {result['avg_time']:.2f} min")
        
        if result['description'] != "No shortcut":
            print(f"  Change: {time_change:+.2f} min ({change_pct:+.1f}%)")
            if time_change > 0:
                print(f"  ⚠️  PARADOX: Adding road made things worse!")
            elif time_change < 0:
                print(f"  ✓ Improvement: Adding road helped")
            else:
                print(f"  ∼ No change")
    
    return results


def visualize_multiple_scenarios():
    """Visualize multiple scenarios side by side."""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    axes = axes.flatten()
    
    scenarios = [
        (False, None, "No Shortcut"),
        (True, 0, "Free Shortcut (Paradox)"),
        (True, 10, "Moderate Shortcut"),
        (True, 30, "Expensive Shortcut"),
    ]
    
    for idx, (with_shortcut, shortcut_cost, title) in enumerate(scenarios):
        if shortcut_cost is not None:
            graph = create_braess_network(with_shortcut=True, shortcut_cost=shortcut_cost)
        else:
            graph = create_braess_network(with_shortcut=False)
        
        od_paths, path_flows = graph.compute_user_equilibrium(max_iterations=1000)
        avg_time = graph.get_average_travel_time()
        
        graph.visualize(f"{title}\nAvg time: {avg_time:.1f} min", ax=axes[idx])
    
    plt.tight_layout()
    plt.show()


# Main test execution
if __name__ == "__main__":
    print("=" * 60)
    print("TRAFFIC NETWORK EQUILIBRIUM SIMULATION")
    print("=" * 60)
    
    # Run comprehensive tests
    results = test_braess_paradox()
    
    # Visualize scenarios
    visualize_multiple_scenarios()
    
    # Test flow conservation with complex network
    print(f"\n{'='*60}")
    print("TESTING COMPLEX NETWORK")
    print(f"{'='*60}")
    
    complex_graph = create_complex_braess_network()
    od_paths, path_flows = complex_graph.compute_user_equilibrium(max_iterations=1500)
    
    print(f"\nComplex network results:")
    print(f"  Average travel time: {complex_graph.get_average_travel_time():.2f} min")
    print(f"  Total system cost: {complex_graph.get_total_system_cost():.2f}")
    
    complex_graph.visualize("Complex Braess-like Network")