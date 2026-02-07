import sys
from io import StringIO
import tkinter as tk
from tkinter import messagebox, BooleanVar, StringVar, Radiobutton, Checkbutton, Listbox, END, filedialog
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import datetime  # ADD THIS IMPORT for timestamp

# Import your model
from ProjetGraphe_BraessParadox import TrafficGraph, create_braess_network, linear_cost_func, constant_cost_func


class TrafficGUI:
    def __init__(self, master):
        self.master = master
        master.title("Traffic Network Simulator")
        
        self.graph = TrafficGraph()
        
        # For capturing print output during computation
        self.old_stdout = sys.stdout
        self.output_capture = StringIO()
        
        self._build_ui()
        
    def _build_ui(self):
        # ───── Node section ─────
        tk.Label(self.master, text="Add Node:").grid(row=0, column=0, sticky="e")
        self.node_entry = tk.Entry(self.master)
        self.node_entry.grid(row=0, column=1)
        tk.Button(self.master, text="Add Node", command=self.add_node).grid(row=0, column=2)
        
        tk.Label(self.master, text="Nodes:").grid(row=1, column=0, sticky="ne")
        self.node_list = Listbox(self.master, height=6, width=20)
        self.node_list.grid(row=1, column=1, columnspan=2, sticky="nsew")
        
        # ───── Edge section ─────
        tk.Label(self.master, text="Add Edge:").grid(row=2, column=0, sticky="e")
        
        tk.Label(self.master, text="From:").grid(row=3, column=0, sticky="e")
        self.from_entry = tk.Entry(self.master)
        self.from_entry.grid(row=3, column=1)
        
        tk.Label(self.master, text="To:").grid(row=4, column=0, sticky="e")
        self.to_entry = tk.Entry(self.master)
        self.to_entry.grid(row=4, column=1)
        
        self.bidirect = BooleanVar(value=False)
        Checkbutton(self.master, text="Bidirectional", variable=self.bidirect).grid(row=5, column=1, sticky="w")
        
        self.type_var = StringVar(value="linear")
        tk.Radiobutton(self.master, text="Linear (normal road)", variable=self.type_var, value="linear").grid(row=6, column=0, columnspan=2, sticky="w")
        tk.Radiobutton(self.master, text="Constant (highway)", variable=self.type_var, value="constant").grid(row=7, column=0, columnspan=2, sticky="w")
        
        tk.Label(self.master, text="Params (linear: a b | constant: c)").grid(row=8, column=0, sticky="e")
        self.param_entry = tk.Entry(self.master)
        self.param_entry.grid(row=8, column=1)
        
        tk.Button(self.master, text="Add Edge", command=self.add_edge).grid(row=9, column=0, columnspan=3, pady=4)
        
        # ───── OD section ─────
        tk.Label(self.master, text="OD Pair:").grid(row=10, column=0, sticky="e")
        
        tk.Label(self.master, text="Origin:").grid(row=11, column=0, sticky="e")
        self.origin_entry = tk.Entry(self.master)
        self.origin_entry.grid(row=11, column=1)
        
        tk.Label(self.master, text="Destination:").grid(row=12, column=0, sticky="e")
        self.dest_entry = tk.Entry(self.master)
        self.dest_entry.grid(row=12, column=1)
        
        tk.Label(self.master, text="Demand:").grid(row=13, column=0, sticky="e")
        self.demand_entry = tk.Entry(self.master)
        self.demand_entry.grid(row=13, column=1)
        
        tk.Button(self.master, text="Add OD", command=self.add_od).grid(row=14, column=0, columnspan=3, pady=4)
        
        # ───── Actions ─────
        tk.Button(self.master, text="Compute User Equilibrium", command=self.compute_eq).grid(row=15, column=0, columnspan=3, pady=8)
        
        tk.Label(self.master, text="Output:").grid(row=16, column=0, sticky="ne")
        self.output_text = tk.Text(self.master, height=10, width=50, wrap="word")
        self.output_text.grid(row=16, column=1, columnspan=2, sticky="nsew")
        
        tk.Button(self.master, text="Visualize", command=self.visualize).grid(row=17, column=0, columnspan=3, pady=4)
        
        # ───── New buttons ─────
        tk.Button(self.master, text="Clear All", command=self.clear_all, bg="lightcoral").grid(row=18, column=0, pady=4)
        tk.Button(self.master, text="Save Network", command=self.save_network, bg="lightgreen").grid(row=18, column=1, pady=4)
        tk.Button(self.master, text="Load Network", command=self.load_network, bg="lightblue").grid(row=18, column=2, pady=4)
        
        # ───── NEW: Save Log Button ─────
        tk.Button(self.master, text="Save Log", command=self.save_log, bg="lightyellow").grid(row=19, column=0, pady=4)
        
        # Demo buttons
        tk.Button(self.master, text="Load Braess (no shortcut)", command=self.load_braess_without).grid(row=19, column=1, pady=4)
        tk.Button(self.master, text="Load Braess (with shortcut)", command=self.load_braess_with).grid(row=19, column=2, pady=4)
        
        # Matplotlib canvas (right side)
        self.fig = Figure(figsize=(6, 6))
        self.ax = self.fig.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.master)
        self.canvas.get_tk_widget().grid(row=0, column=3, rowspan=20, padx=10, sticky="nsew")
        
        # Make columns expandable
        self.master.grid_columnconfigure(1, weight=1)
        self.master.grid_columnconfigure(3, weight=3)
        self.master.grid_rowconfigure(16, weight=1)

        # ──── Enter key bindings ────
        self.node_entry.bind("<Return>", lambda event: self.add_node())
        self.from_entry.bind("<Return>", lambda event: self.add_edge())
        self.to_entry.bind("<Return>", lambda event: self.add_edge())
        self.param_entry.bind("<Return>", lambda event: self.add_edge())
        self.origin_entry.bind("<Return>", lambda event: self.add_od())
        self.dest_entry.bind("<Return>", lambda event: self.add_od())
        self.demand_entry.bind("<Return>", lambda event: self.add_od())
        self.node_entry.focus_set()

    # ─────────────────────── Existing Methods ───────────────────────
    def add_node(self):
        node = self.node_entry.get().strip()
        if not node:
            return
        if node in self.graph.nodes:
            return
        self.graph.add_node(node)
        self.node_list.insert(END, node)
        self.node_entry.delete(0, END)

    def add_edge(self):
        u = self.from_entry.get().strip()
        v = self.to_entry.get().strip()
        if not u or not v:
            return
        if u not in self.graph.nodes or v not in self.graph.nodes:
            return
        
        typ = self.type_var.get()
        params_str = self.param_entry.get().strip()
        if not params_str:
            return
        try:
            params = params_str.split()
            if typ == "linear":
                if len(params) != 2: return
                a, b = map(float, params)
                func = linear_cost_func(a, b)
            else:
                if len(params) != 1: return
                c = float(params[0])
                func = constant_cost_func(c)
        except:
            return

        if self.bidirect.get():
            self.graph.add_bidirectional_edge(u, v, func)
            self.output_text.insert(END, f"Added bidirectional {u} ↔ {v}\n")
        else:
            self.graph.add_edge(u, v, func)
            self.output_text.insert(END, f"Added directed {u} → {v}\n")
        
        self.from_entry.delete(0, END)
        self.to_entry.delete(0, END)
        self.param_entry.delete(0, END)

    def add_od(self):
        o = self.origin_entry.get().strip()
        d = self.dest_entry.get().strip()
        dem_str = self.demand_entry.get().strip()
        if not (o and d and dem_str):
            return
        try:
            demand = float(dem_str)
        except:
            return
        if o not in self.graph.nodes or d not in self.graph.nodes:
            return
        
        self.graph.add_od_demand(o, d, demand)
        self.output_text.insert(END, f"OD pair added: {o} → {d}  ({demand} veh/h)\n")
        
        self.origin_entry.delete(0, END)
        self.dest_entry.delete(0, END)
        self.demand_entry.delete(0, END)

    def compute_eq(self):
        if not self.graph.od_pairs:
            messagebox.showwarning("No OD pairs", "Please add at least one origin-destination demand")
            return
        
        self.output_text.insert(END, "\n" + "="*60 + "\nComputing User Equilibrium...\n")
        self.output_text.see(END)
        self.master.update()
        
        sys.stdout = self.output_capture
        try:
            self.graph.compute_user_equilibrium(max_iterations=500)
            cost = self.graph.get_total_system_cost()
            avg = self.graph.get_average_travel_time()
            
            captured = self.output_capture.getvalue()
            self.output_text.insert(END, captured)
            self.output_text.insert(END, f"\nFinal results:\n"
                                       f"Total system cost   : {cost:12.1f}\n"
                                       f"Average travel time : {avg:12.2f} min\n")
            
            # Add edge flows to output
            self.output_text.insert(END, "\n=== EDGE FLOWS ===\n")
            for (u, v), data in sorted(self.graph.edges.items()):
                flow = data['flow']
                cost_val = data['cost_func'](flow)
                self.output_text.insert(END, f"  {u} -> {v}: {flow:.2f} vehicles, {cost_val:.2f} min\n")
            
        except Exception as e:
            self.output_text.insert(END, f"\nERROR during equilibrium computation:\n{str(e)}\n")
        finally:
            sys.stdout = self.old_stdout
            self.output_capture = StringIO()
            self.output_text.see(END)
    
    def visualize(self):
        self.ax.clear()
        self.graph.visualize(title="Current Traffic Network", ax=self.ax)
        self.canvas.draw()
    
    def clear_all(self):
        response = messagebox.askyesno("Clear All", 
                                      "Are you sure you want to clear everything?\n"
                                      "This will remove all nodes, edges, and OD pairs.")
        if response:
            self.graph = TrafficGraph()
            self.node_list.delete(0, END)
            self.output_text.delete(1.0, END)
            self.ax.clear()
            self.ax.set_title("Cleared Network")
            self.ax.text(0.5, 0.5, "Network Cleared\nAdd nodes and edges to begin", 
                        ha='center', va='center', transform=self.ax.transAxes,
                        fontsize=12, color='gray')
            self.ax.axis('off')
            self.canvas.draw()
            self.node_entry.delete(0, END)
            self.from_entry.delete(0, END)
            self.to_entry.delete(0, END)
            self.param_entry.delete(0, END)
            self.origin_entry.delete(0, END)
            self.dest_entry.delete(0, END)
            self.demand_entry.delete(0, END)
            self.bidirect.set(False)
            self.type_var.set("linear")
            self.output_text.insert(END, "=== All data cleared ===\n")
            self.output_text.see(END)
    
    def load_braess_without(self):
        self.graph = create_braess_network(with_shortcut=False)
        self._refresh_node_list()
        self.output_text.insert(END, "Loaded classic Braess network (WITHOUT shortcut)\n")
        self.visualize()
    
    def load_braess_with(self):
        self.graph = create_braess_network(with_shortcut=True)
        self._refresh_node_list()
        self.output_text.insert(END, "Loaded classic Braess network (WITH shortcut)\n")
        self.visualize()
    
    def _refresh_node_list(self):
        self.node_list.delete(0, END)
        for node in sorted(self.graph.nodes):
            self.node_list.insert(END, node)

    # ─────────────────────── Save and Load Network ───────────────────────
    def save_network(self):
        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Save Network As"
        )
        if not filepath:
            return
        
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write("# Traffic Network - Easy to edit\n\n")
                f.write("## Nodes\n")
                for node in sorted(self.graph.nodes):
                    f.write(f"{node}\n")
                
                f.write("\n## Edges\n")
                f.write("# Format: from to type params  (bidirectional marked with <->)\n")
                for (u, v) in sorted(self.graph.edges.keys()):
                    edge = self.graph.edges[(u, v)]
                    flow = edge['flow']
                    func = edge['cost_func']
                    if func(0) == func(100):  # constant
                        typ = "constant"
                        c = func(0)
                        params = f"{c}"
                    else:
                        # linear: find a and b
                        a = func(0)
                        b = (func(100) - a) / 100
                        typ = "linear"
                        params = f"{a} {b}"
                    bidirectional = " <-> " if (v, u) in self.graph.edges else " -> "
                    f.write(f"{u}{bidirectional}{v} {typ} {params}\n")
                
                f.write("\n## OD Pairs\n")
                f.write("# Format: origin destination demand\n")
                for (o, d), demand in self.graph.od_pairs.items():
                    f.write(f"{o} {d} {demand}\n")
            
            self.output_text.insert(END, f"Network saved to {filepath}\n")
            self.output_text.see(END)
        except Exception as e:
            messagebox.showerror("Save Error", f"Could not save file:\n{e}")

    def load_network(self):
        filepath = filedialog.askopenfilename(
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Load Network"
        )
        if not filepath:
            return
        
        try:
            self.clear_all()
            with open(filepath, "r", encoding="utf-8") as f:
                lines = [line.strip() for line in f.readlines() if line.strip() and not line.startswith("#")]
            
            for line in lines:
                if " " not in line:
                    # Node
                    self.graph.add_node(line)
                elif "->" in line or "<->" in line:
                    parts = line.split(" ")
                    u = parts[0]
                    arrow = parts[1]
                    v = parts[2]
                    typ = parts[3]
                    params = " ".join(parts[4:]).strip()
                    if typ == "linear":
                        a, b = map(float, params.split())
                        func = linear_cost_func(a, b)
                    else:
                        params=params.strip().split(' ')[0]
                        c = float(params)
                        func = constant_cost_func(c)
                    self.graph.add_edge(u, v, func)
                    if arrow == "<->" and (v, u) not in self.graph.edges:
                        self.graph.add_edge(v, u, func)
                else:
                    # OD pair
                    o, d, demand = line.split()
                    self.graph.add_od_demand(o, d, float(demand))
            
            self._refresh_node_list()
            self.output_text.insert(END, f"Network loaded from {filepath}\n")
            self.visualize()
        except Exception as e:
            messagebox.showerror("Load Error", 
                f"Could not load the file. It may be corrupted or in wrong format.\n\nError: {e}\n\n"
                "The network was not changed.")

    # ─────────────────────── NEW: Save Log Method ───────────────────────
    def save_log(self):
        """
        Save the current output text to a log file with timestamp.
        Includes network configuration, equilibrium results, and edge flows.
        """
        if not self.graph.nodes:
            messagebox.showinfo("No Network", "There is no network to save. Please create or load a network first.")
            return
        
        # Ask for file location
        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("Log files", "*.log"), ("All files", "*.*")],
            title="Save Simulation Log As",
            initialfile=f"traffic_log_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        )
        
        if not filepath:
            return
        
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                # Header with timestamp
                f.write("=" * 70 + "\n")
                f.write("TRAFFIC NETWORK SIMULATION LOG\n")
                f.write("=" * 70 + "\n\n")
                
                f.write(f"Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                
                # Network Configuration
                f.write("NETWORK CONFIGURATION\n")
                f.write("-" * 30 + "\n")
                f.write(f"Nodes ({len(self.graph.nodes)}): {', '.join(sorted(self.graph.nodes))}\n")
                f.write(f"Edges ({len(self.graph.edges)}):\n")
                for (u, v) in sorted(self.graph.edges.keys()):
                    edge = self.graph.edges[(u, v)]
                    flow = edge['flow']
                    func = edge['cost_func']
                    if func(0) == func(100):  # constant
                        cost_type = f"constant({func(0):.1f})"
                    else:
                        a = func(0)
                        b = (func(100) - a) / 100
                        cost_type = f"linear({a:.1f} + {b:.4f}*flow)"
                    f.write(f"  {u} -> {v}: {cost_type}\n")
                
                f.write(f"\nOD Pairs ({len(self.graph.od_pairs)}):\n")
                for (o, d), demand in self.graph.od_pairs.items():
                    f.write(f"  {o} -> {d}: {demand:.0f} vehicles/hour\n")
                
                # Equilibrium Results (if computed)
                f.write("\n\nEQUILIBRIUM RESULTS\n")
                f.write("-" * 30 + "\n")
                
                if any(data['flow'] > 0 for data in self.graph.edges.values()):
                    f.write(f"Total system cost: {self.graph.get_total_system_cost():.1f}\n")
                    f.write(f"Average travel time: {self.graph.get_average_travel_time():.2f} min\n")
                    f.write(f"Total vehicles: {sum(self.graph.od_pairs.values()):.0f}\n\n")
                    
                    f.write("Edge Flows:\n")
                    for (u, v), data in sorted(self.graph.edges.items()):
                        flow = data['flow']
                        if flow > 0:
                            cost = data['cost_func'](flow)
                            f.write(f"  {u} -> {v}: {flow:.1f} vehicles, {cost:.2f} min\n")
                else:
                    f.write("Equilibrium not yet computed.\n")
                
                # Output Console Content
                f.write("\n\nCONSOLE OUTPUT\n")
                f.write("-" * 30 + "\n")
                console_text = self.output_text.get("1.0", END).strip()
                if console_text:
                    f.write(console_text)
                else:
                    f.write("No console output yet.\n")
                
                f.write("\n" + "=" * 70 + "\n")
                f.write("END OF LOG\n")
                f.write("=" * 70 + "\n")
            
            # Show success message
            self.output_text.insert(END, f"\n✓ Log saved to: {filepath}\n")
            self.output_text.see(END)
            
            messagebox.showinfo("Log Saved", 
                               f"Simulation log successfully saved to:\n{filepath}\n\n"
                               f"The log includes:\n"
                               f"• Network configuration\n"
                               f"• Equilibrium results\n"
                               f"• Edge flow details\n"
                               f"• Complete console output")
                               
        except Exception as e:
            messagebox.showerror("Save Error", 
                                f"Could not save log file:\n{str(e)}\n\n"
                                "Please check if you have write permissions to the selected location.")


if __name__ == "__main__":
    root = tk.Tk()
    app = TrafficGUI(root)
    app.visualize() # Initial empty visualization
    root.mainloop()