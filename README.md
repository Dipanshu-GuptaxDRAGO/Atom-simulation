# ⚛️ Atom Simulation

A Python-based atomic visualization project built with **Pygame**, designed to visualize simplified atomic structures, electron distribution and orbital motion through an interactive simulation interface.

The project currently provides a 2D representation of an atom with configurable atomic number, charge, simulation speed and visual scale. It is being developed with the long-term goal of evolving into a more advanced scientific visualization and simulation tool.

## ✨ Features

### Currently Implemented

- **Atomic Number Configuration** — Change the atomic number to visualize different atomic structures.
- **Electron Distribution** — Electrons are distributed across shells using a simplified shell-capacity model.
- **Electron Motion Animation** — Visualizes electron movement along circular shell paths.
- **Charge Configuration** — Modify the charge of the simulated atom to represent simplified ion configurations.
- **Simulation Speed Control** — Adjust the simulation tick/FPS parameter to control the apparent electron movement speed.
- **Visual Scale Control** — Change the simulation's scale exponent to adjust the displayed size of the atomic structure.
- **Interactive Interface** — Modify simulation parameters through the graphical interface.
- **Dynamic Rendering** — The atomic visualization updates based on the selected parameters.

## 🛠️ Tech Stack

- **Python** — Core programming language.
- **Pygame** — Graphics rendering, animation and interactive interface.
- **Math module** — Mathematical calculations for electron positioning, orbital motion and scaling.

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- pip

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Dipanshu-GuptaxDRAGO/Atom-simulation.git
   ```

2. Navigate to the project directory:

   ```bash
   cd atom-simulation
   ```

3. Install the required dependency:

   ```bash
   pip install pygame
   ```

4. Run the simulation:

   ```bash
   python simp.py
   ```

## 🎮 Controls & Parameters

The simulation provides interactive input fields to modify the following parameters:

| Parameter | Description |
|---|---|
| Atomic Number | Defines the atomic number used to determine the simulated electron count and shell distribution. |
| Charge | Adjusts the electron count to represent a simplified positively or negatively charged atom. |
| Tick / FPS | Adjusts the simulation's electron animation speed parameter. |
| Scale (10^) | Adjusts the visual scale exponent of the atomic structure. |

Parameters can be edited through the interface by selecting the respective input field, entering a value and pressing `Enter`.

## 🧪 How It Works

The simulation uses a simplified mathematical model to visualize atomic structures.

- Electron shells are represented by concentric circular paths.
- Electrons are positioned and animated along these paths.
- Shell capacities are calculated using the simplified formula:

  \[
  N_{\text{max}} = 2n^2
  \]

  where \(n\) represents the shell index.

- Atomic size is visually scaled using a configurable scale exponent.
- Electron positions are calculated using trigonometric functions to create circular motion.

> **Scientific Disclaimer:** This project currently uses a simplified visual model of atomic structure. Circular electron paths and shell-based distribution are visual approximations and do not represent quantum-mechanical orbitals, probability distributions or the actual behavior of electrons in atoms.

## 🗺️ Development Roadmap

The project is intended to evolve progressively from a basic atomic visualization into a more feature-rich scientific simulation and visualization application.

### Phase 1 — Interface & Visualization Improvements
- Improved UI layout and visual design.
- Better parameter validation and input handling.
- Improved animation stability.
- Atom presets and quick selection.
- More intuitive scaling and simulation controls.

### Phase 2 — Atomic Structure Expansion
- Improved electron configuration representation.
- Element-specific visualization presets.
- Proton and neutron visualization.
- Nucleus representation.
- Isotope configuration.
- More informative atomic structure display.

### Phase 3 — Advanced Visualization
- Transition from 2D to 3D visualization.
- Three-dimensional shell and orbital visualization.
- Camera rotation, zoom and perspective controls.
- Improved visual rendering and animation.
- Custom visualization modes.

### Phase 4 — Scientific Modeling
- More scientifically informed atomic visualization.
- Probability-based electron cloud visualization.
- Orbital representations such as s, p and selected d orbitals.
- Better distinction between visualization models and physical interpretation.
- Educational explanations for atomic concepts.

### Phase 5 — Interactive Learning & Exploration
- Interactive element exploration.
- Atomic information panels.
- Electron configuration explanations.
- Guided experiments and visualization modes.
- Comparative visualization of different elements and ions.

*The roadmap represents future development goals and does not imply that these features are currently implemented.*

## 📂 Project Structure

```text
Atom-Simulation/
│
├── simp.py
├── README.md
└── ...
```

The project structure may evolve as additional modules, visualization components and simulation features are introduced.

## 🎯 Project Objective

The objective of this project is to develop an interactive atomic visualization tool that combines programming, mathematical modeling, graphics and scientific exploration.

Beyond its current implementation, the project aims to explore more advanced visualization techniques, improved representations of atomic structures and interactive educational features.

## 📜 License

License information will be added as the project develops.

---

**Built with Python and Pygame.**
