Traffic Network Simulator – Braess Paradox Demonstration
========================================================

Braess' paradox traffic assignment simulator with user equilibrium computation
using Method of Successive Averages (MSA). Includes classic Braess network examples
and a simple graphical interface for building/editing networks.



Known Issues / Limitations
──────────────────────────
1. Path enumeration is limited to max 20 simple paths per OD pair
   → very large or dense networks may miss some low-flow equilibrium paths

2. Numerical precision / convergence
   - MSA with step size 1/(n+1) converges slowly on some networks
   - Flow conservation is not strictly enforced due to floating point issues

3. No multi-class / stochastic user equilibrium / dynamic assignment
   Only deterministic user equilibrium (Wardrop's first principle)

4. Visualization can become cluttered with > 12–15 nodes


Build Instructions
──────────────────
No compilation is needed – pure Python project.

Required packages:
    numpy
    matplotlib
    networkx
    tkinter           (usually comes with standard Python)

Install dependencies (recommended in virtual environment):

    python -m venv venv
    source venv/bin/activate    # Linux/macOS
    venv\Scripts\activate       # Windows

    pip install numpy matplotlib networkx


Run Instructions
────────────────

1. Run the graphical interface (recommended):

    python ProjetGraphe_BraessParadox_GUI.py

    → opens window where you can:
      • build networks manually
      • load classic Braess examples
      • compute user equilibrium
      • visualize flows
      • save/load networks & logs

2. Run command-line tests / demonstration:

    python ProjetGraphe_BraessParadox.py

    → executes:
      • Braess paradox demonstration with different shortcut costs
      • multiple visualizations (matplotlib figures)
      • complex network test


Quick built-in demonstrations:

    # Classic Braess paradox comparison (console + plots)
    python ProjetGraphe_BraessParadox.py

    # Just the paradox table (no plots)
    # → comment out visualize_multiple_scenarios() at bottom of file

Inside the GUI you can also quickly test:
    • "Load Braess (no shortcut)"
    • "Load Braess (with shortcut)"
    • Compute equilibrium → Visualize

Author / Contact Information
────────────────────────────
Name      : [Baratli Youssef]
Email     : [youssef.bartli@etudiant-isi.utm.tn]
Date      : January 2026

