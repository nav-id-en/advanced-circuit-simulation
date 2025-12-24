# Circuit Theory Analysis & Simulation

> Advanced circuit analysis combining analytical methods, numerical simulation, and Monte Carlo techniques for robust electronic system design.

## Overview

This repository contains comprehensive circuit theory analysis spanning four key areas: fundamental circuit principles, statistical analysis of filter circuits, frequency response characterization, and nonlinear system dynamics. Each chapter demonstrates practical engineering approaches to circuit design and validation.

## Project Structure

```
├── CH1/    # Fundamental Circuit Analysis
├── CH2/    # Twin-T Notch Filter & Monte Carlo Analysis  
├── CH3/    # Sallen-Key Filters & Frequency Response
└── CH4/    # Nonlinear Dynamics & Lorenz Systems
```

## Key Engineering Contributions

### Statistical Circuit Analysis (CH2)
- **Monte Carlo simulation** of Twin-T notch filter with component tolerances
- **Robustness analysis** using 10,000 sample iterations with 5% component variation
- **Frequency response characterization** across 1-1000 Hz range
- Validates 95% confidence intervals for critical frequency performance

### Advanced Filter Design (CH3)  
- **Second-order Sallen-Key low-pass filter** implementation
- **Twin-T notch filter** for precise frequency rejection
- LTSpice simulation validation with parametric analysis
- Comprehensive frequency domain characterization

### Nonlinear System Dynamics (CH4)
- **Lorenz attractor** circuit implementation using op-amp topology  
- **Numerical integration** via Euler forward method and RK45
- **3D trajectory visualization** and phase space analysis
- Real-time animation of chaotic system evolution

## Technical Highlights

- **Hybrid simulation approach**: Combines SPICE-level accuracy with Python flexibility
- **Statistical validation**: Monte Carlo methods ensure design robustness
- **Multi-domain analysis**: Time, frequency, and phase space characterization
- **Professional documentation**: Complete with circuit schematics and performance metrics

## Tools & Technologies

- **LTSpice**: Circuit simulation and AC analysis
- **Python**: NumPy, SciPy, Matplotlib for numerical computation
- **PSpice**: Advanced circuit modeling and verification
- **Mathematical modeling**: Differential equations and transfer functions

## Engineering Impact

This work demonstrates systematic approaches to circuit design validation, from linear filter analysis to chaotic system characterization. The statistical methods ensure robust performance under real-world component variations, while the nonlinear analysis explores advanced circuit behaviors essential for modern electronic systems.

---

*Developed as part of advanced circuit theory coursework, emphasizing practical engineering methodologies and industry-standard simulation tools.*