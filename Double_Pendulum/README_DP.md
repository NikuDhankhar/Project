# Double Pendulum Simulation

A computational physics project simulating a double pendulum using two numerical integration methods: a custom **Fourth-Order Runge–Kutta (RK4)** solver and SciPy's **DOP853** solver.

This project investigates the motion of a nonlinear, coupled dynamical system, visualizes its behavior through animations, compares the two numerical solutions, and evaluates the conservation of total mechanical energy.

## 1. Overview

A double pendulum consists of two simple pendulums connected in series, with the second attached to the bob of the first. Its motion is governed by coupled, nonlinear differential equations derived from the **Euler–Lagrange equations**.

Because the system is sensitive to initial conditions and numerical precision, it provides a practical benchmark for comparing fixed-step and adaptive high-order ODE solvers.

## 2. Physical Parameters

| Parameter | Value | Description |
| :--- | ---: | :--- |
| $m_1$ | 1 kg | Mass of the first bob |
| $m_2$ | 4 kg | Mass of the second bob |
| $l_1$ | 1 m | Length of the first rod |
| $l_2$ | 2 m | Length of the second rod |
| $g$ | 9.8 m/s² | Acceleration due to gravity |

### Initial Conditions

With angles measured from the downward vertical, the initial state vector is:

$$U_0 = \begin{bmatrix} \theta_1(0) \\ \omega_1(0) \\ \theta_2(0) \\ \omega_2(0) \end{bmatrix} = \begin{bmatrix} 120^\circ \\ 0\ \text{rad/s} \\ -10^\circ \\ 0\ \text{rad/s} \end{bmatrix}$$

*(Angles are converted to radians before integration: $\theta_1(0) = \frac{2\pi}{3}\ \text{rad}$, $\theta_2(0) = -\frac{\pi}{18}\ \text{rad}$.)*

The simulation runs from $t = 0\ \text{s}$ to $t = 15\ \text{s}$ using **1000** evaluation points ($\Delta t \approx 0.015\ \text{s}$).

## 3. Equations of Motion

The equations of motion are derived from the Euler–Lagrange equation:

$$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_i}\right) - \frac{\partial L}{\partial q_i} = 0$$

where $L = T - V$ is the Lagrangian, $T$ is the kinetic energy, and $V$ is the potential energy.

Defining:

$$\delta = \theta_1 - \theta_2, \qquad M = m_1 + m_2, \qquad D = m_1 + m_2\sin^2\delta$$

the angular accelerations are:

$$\alpha_1 = \frac{-m_2 l_2 \omega_2^2 \sin\delta - M g \sin\theta_1 - m_2 \cos\delta \left(l_1 \omega_1^2 \sin\delta - g \sin\theta_2\right)}{l_1 D}$$

$$\alpha_2 = \frac{M\left(l_1 \omega_1^2 \sin\delta - g \sin\theta_2\right) + m_2 l_2 \omega_2^2 \sin\delta\cos\delta + M g \sin\theta_1\cos\delta}{l_2 D}$$

Rewriting this as a first-order system of four ODEs gives:

$$\frac{dU}{dt} = \begin{bmatrix} \omega_1 \\ \alpha_1 \\ \omega_2 \\ \alpha_2 \end{bmatrix}$$

## 4. Numerical Methods

### 4.1 Fourth-Order Runge–Kutta (RK4)

A custom fixed-step RK4 solver is imported from a separate module:

```python
from rk4 import RK4
```

The state derivative function, initial conditions, and time array are passed to `RK4`. Execution time is measured with Python's built-in `time.perf_counter()`.

### 4.2 SciPy DOP853

The reference solution is computed using `scipy.integrate.solve_ivp()` with `method="DOP853"`, an explicit 8th-order adaptive Runge–Kutta method.

Solver tolerances:
- Relative tolerance: `rtol = 1e-11`
- Absolute tolerance: `atol = 1e-13`

Both solvers are evaluated at the same time points for direct comparison.

## 5. Visualization and Analysis

### 5.1 Animations
Matplotlib's `FuncAnimation` converts $(\theta_1, \theta_2)$ to Cartesian coordinates to animate both bobs and trace the trajectory of the second bob. Separate GIFs are generated for the RK4 and SciPy DOP853 solutions.

### 5.2 Angular Displacement Comparison
Both $\theta_1(t)$ and $\theta_2(t)$ from RK4 and DOP853 are plotted together against time on separate figures to visually inspect agreement.

### 5.3 Difference Between Numerical Solutions
The pointwise absolute differences between the two solvers are computed as:

$$\Delta\theta_1(t) = \left\vert{}\theta_{1,\mathrm{RK4}}(t) - \theta_{1,\mathrm{SciPy}}(t)\right\vert{}, \qquad \Delta\theta_2(t) = \left\vert{}\theta_{2,\mathrm{RK4}}(t) - \theta_{2,\mathrm{SciPy}}(t)\right\vert{}$$

These differences are plotted on a logarithmic vertical scale (`semilogy`) to track divergence across orders of magnitude, alongside their maximum values.

### 5.4 Conservation of Mechanical Energy
For both solutions, total mechanical energy $E = T + V$ is computed using:

$$T = \frac{1}{2}(m_1 + m_2)l_1^2\omega_1^2 + \frac{1}{2}m_2 l_2^2\omega_2^2 + m_2 l_1 l_2 \omega_1 \omega_2 \cos(\theta_1 - \theta_2)$$

$$V = -(m_1 + m_2)g l_1 \cos\theta_1 - m_2 g l_2 \cos\theta_2$$

To evaluate numerical accuracy and energy drift, the relative energy error is plotted on a logarithmic scale:

$$\epsilon(t) = \left\vert{}\frac{E(t) - E(0)}{E(0)}\right\vert{}$$

## 6. Results

| Quantity | Maximum Difference (RK4 vs. DOP853) |
| :--- | ---: |
| $\theta_1$ | 0.40490 rad |
| $\theta_2$ | 0.21849 rad |

These deviations reflect the chosen parameters, step size, and the double pendulum's sensitivity to small numerical errors over time.

**Generated outputs:**
- Double pendulum animations (RK4 and SciPy DOP853)
- Angular displacement comparisons for $\theta_1(t)$ and $\theta_2(t)$
- Logarithmic plot of angular differences
- Total mechanical energy and relative energy error plots

## 7. Technologies Used

- **Python** — Numerical simulation and scripting
- **NumPy** — Array operations and math utilities
- **Matplotlib** — Plotting and animation
- **SciPy** — Adaptive ODE integration (`DOP853`)
- **`time` (standard library)** — Execution timing via `perf_counter()`

## 8. Project Structure

```text
Double-Pendulum/
├── double_pendulum.ipynb      # Main simulation and analysis notebook
├── rk4.py                     # Custom RK4 solver implementation
├── double_pendulum_rk4.gif    # Animation generated from RK4
├── test_scipy.gif             # Animation generated from SciPy DOP853
└── README.md
```

## 9. How to Run

1. Clone or download this repository.
2. Install the required packages:
   ```bash
   pip install numpy matplotlib scipy pillow jupyter
   ```
3. Ensure `rk4.py` is in the same directory as `double_pendulum.ipynb`.
4. Open `double_pendulum.ipynb` in Jupyter Notebook or JupyterLab and run all cells sequentially.

## 10. Conclusion

This project demonstrates how a fixed-step RK4 solver compares against an adaptive 8th-order solver (DOP853) on a nonlinear coupled dynamical system. Evaluating angular divergence alongside relative energy error highlights how discretization errors accumulate in chaotic systems over time.
