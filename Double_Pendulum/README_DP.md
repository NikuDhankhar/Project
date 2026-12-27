# Double Pendulum Simulation

A computational physics project involving the numerical simulation of a double pendulum using two different numerical approaches: a self-implemented **Fourth-Order Runge–Kutta (RK4) method** and SciPy's **DOP853 solver**.

The project investigates the motion of a nonlinear coupled dynamical system, visualizes its behaviour through animations, compares the numerical solutions, and examines the conservation of total mechanical energy.

## 1. Overview

A double pendulum consists of two pendulums connected in series, with the second pendulum attached to the first. Its motion is governed by coupled nonlinear differential equations.

Unlike a simple pendulum, a double pendulum can exhibit highly sensitive and complex motion, making it an interesting system for studying nonlinear dynamics and numerical methods.

In this project, the equations of motion are obtained using the **Euler–Lagrange equations** and solved numerically using two different methods.

## 2. Physical Parameters

The simulation uses the following parameters:

| Parameter | Value | Description |
|:---|---:|:---|
| $m_1$ | 1 kg | Mass of first bob |
| $m_2$ | 4 kg | Mass of second bob |
| $l_1$ | 1 m | Length of first rod |
| $l_2$ | 2 m | Length of second rod |
| $g$ | 9.8 m/s² | Acceleration due to gravity |

### Initial Conditions

The initial state vector is defined as

$$
U_0 =
\begin{bmatrix}
\theta_1(0)\\
\omega_1(0)\\
\theta_2(0)\\
\omega_2(0)
\end{bmatrix}
=
\begin{bmatrix}
120^\circ\\
0\\
-10^\circ\\
0
\end{bmatrix}
$$

Here, the angles are measured from the downward vertical.

The simulation is performed over a time interval of 0–15 seconds using 1000 evaluation points.

## 3. Equations of Motion

The equations of motion are derived using the Euler–Lagrange formulation:

$$
\frac{d}{dt}
\left(
\frac{\partial L}{\partial \dot{q}_i}
\right)
-
\frac{\partial L}{\partial q_i}
=0
$$

where $L=T-V$ is the Lagrangian, $T$ is kinetic energy, and $V$ is potential energy.

Defining

$$
\delta=\theta_1-\theta_2
$$

$$
M=m_1+m_2
$$

$$
D=m_1+m_2\sin^2\delta
$$

the angular accelerations are

$$
\alpha_1 =
\frac{
-m_2l_2\omega_2^2\sin\delta
-Mg\sin\theta_1
-m_2\cos\delta
\left(
l_1\omega_1^2\sin\delta-g\sin\theta_2
\right)
}{
l_1D
}
$$

and

$$
\alpha_2 =
\frac{
M\left(
l_1\omega_1^2\sin\delta-g\sin\theta_2
\right)
+m_2l_2\omega_2^2\sin\delta\cos\delta
+Mg\sin\theta_1\cos\delta
}{
l_2D
}
$$

The equations are expressed as a system of four first-order differential equations:

$$
\frac{dU}{dt}=
\begin{bmatrix}
\omega_1\\
\alpha_1\\
\omega_2\\
\alpha_2
\end{bmatrix}
$$

## 4. Numerical Methods

### 4.1 Fourth-Order Runge–Kutta (RK4)

The first approach uses a self-implemented fourth-order Runge–Kutta method to solve the system of differential equations.

The implementation is imported from a separate Python module:

```python
from rk4 import RK4
```

The equations of motion are supplied to the solver along with the initial conditions and time array.

The computation time is also measured using Python's `perf_counter()`.

### 4.2 SciPy DOP853

The second approach uses the `solve_ivp()` function from `scipy.integrate`, with the DOP853 integration method.

DOP853 is an explicit adaptive Runge–Kutta method of order 8.

The solver is configured with:

- Relative tolerance: `rtol = 1e-11`
- Absolute tolerance: `atol = 1e-13`

Both methods are evaluated at the same time points to facilitate comparison.

## 5. Visualization and Analysis

### 5.1 Double Pendulum Animation

Animations are generated using Matplotlib's `FuncAnimation`.

The angular coordinates are converted into Cartesian coordinates to visualize the positions of both pendulum bobs.

The animation also displays the trajectory traced by the second bob.

Separate animations are generated using the RK4 and SciPy solutions.

### 5.2 Angular Displacement Comparison

The angular displacements of both pendulums are plotted against time.

The results from RK4 and SciPy DOP853 are displayed on the same graphs to examine the agreement between the two numerical solutions.

Two separate plots are generated:

- First pendulum: $\theta_1(t)$
- Second pendulum: $\theta_2(t)$

### 5.3 Difference Between Numerical Solutions

The absolute differences between the angular displacements obtained using the two methods are calculated:

$$
\Delta\theta_1(t)=
\left|
\theta_{1,\mathrm{RK4}}-
\theta_{1,\mathrm{SciPy}}
\right|
$$

$$
\Delta\theta_2(t)=
\left|
\theta_{2,\mathrm{RK4}}-
\theta_{2,\mathrm{SciPy}}
\right|
$$

These differences are plotted using a logarithmic vertical axis (`semilogy`) to examine their variation over several orders of magnitude.

The maximum differences are also calculated to quantify the overall deviation between the two numerical solutions.

### 5.4 Conservation of Mechanical Energy

The total mechanical energy is calculated for both numerical solutions.

The kinetic energy is

$$
T=
\frac{1}{2}(m_1+m_2)l_1^2\omega_1^2
+\frac{1}{2}m_2l_2^2\omega_2^2
+m_2l_1l_2\omega_1\omega_2
\cos(\theta_1-\theta_2)
$$

The potential energy is

$$
V=
-(m_1+m_2)gl_1\cos\theta_1
-m_2gl_2\cos\theta_2
$$

Therefore, the total mechanical energy is

$$
E=T+V
$$

The energy conservation behaviour is examined by plotting the total energy against time for both methods.

The relative energy error is also calculated:

$$
\epsilon(t)=
\left|
\frac{E(t)-E(0)}{E(0)}
\right|
$$

A logarithmic plot of the relative energy error helps examine the numerical accuracy and energy conservation behaviour of the two methods.

## 6. Results

The simulation produces the following numerical comparisons:

| Quantity | Maximum difference |
|:---|---:|
| $\theta_1$ (RK4 vs SciPy) | 0.40490 rad |
| $\theta_2$ (RK4 vs SciPy) | 0.21849 rad |

These values correspond to the particular parameters, initial conditions, and simulation settings used in this run.

The project also generates:

- Double pendulum animation using RK4.
- Double pendulum animation using SciPy DOP853.
- First angular displacement comparison.
- Second angular displacement comparison.
- Logarithmic plot of angular differences.
- Total mechanical energy comparison.
- Relative energy error comparison.

## 7. Technologies Used

- **Python** – Numerical computation and simulation.
- **NumPy** – Mathematical operations and array manipulation.
- **Matplotlib** – Data visualization and animation.
- **SciPy** – Numerical integration using DOP853.
- **Time** – Measuring computational execution time.

## 8. Project Structure

```text
Double-Pendulum/
│
├── double_pendulum.ipynb
├── rk4.py
├── double_pendulum_rk4.gif
├── test_scipy.gif
└── README.md
```

The `rk4.py` file contains the custom RK4 implementation required to execute the first numerical method.

## 9. How to Run

1. Clone or download the repository.
2. Ensure Python and the required libraries are installed.
3. Place the custom `rk4.py` module in the same directory as the notebook.
4. Open `double_pendulum.ipynb` in Jupyter Notebook or JupyterLab.
5. Execute the cells sequentially.

Install the required packages using:

```bash
pip install numpy matplotlib scipy pillow jupyter
```

## 10. Conclusion

This project explores the numerical simulation of a nonlinear coupled dynamical system through a double pendulum.

By implementing RK4 independently and comparing its results with SciPy's DOP853 solver, the project examines numerical agreement, computational performance, and energy conservation.

The comparison of angular trajectories and their numerical differences provides insight into the behaviour of different integration methods when applied to nonlinear equations of motion.
