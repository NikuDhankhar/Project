# Simple Harmonic Oscillator Simulation

This project explores the numerical solution of the Simple Harmonic Oscillator (SHO) using the Fourth-Order Runge–Kutta (RK4) method in Python.

I started by implementing the RK4 method to solve the equations of motion and then compared the numerical results with the analytical solution. The project was further extended to study damping and external driving forces, along with their effects on the motion of the oscillator.

## 1. Numerical Method

The equation of motion for a simple harmonic oscillator is

$$m\frac{d^2x}{dt^2} + kx = 0$$

or

$$\frac{d^2x}{dt^2} + \omega^2x = 0$$

where

$$\omega = \sqrt{\frac{k}{m}}$$

To solve this equation numerically, it is rewritten as a system of two first-order differential equations:

$$\frac{dx}{dt} = v$$

$$\frac{dv}{dt} = -\omega^2x$$

I implemented the Fourth-Order Runge–Kutta (RK4) method from scratch to solve this system.

## 2. Analytical and Numerical Comparison

For the initial conditions

$$x(0) = 1, \qquad v(0) = 0$$

the analytical solutions are

$$x(t) = \cos(\omega t)$$

$$v(t) = -\omega\sin(\omega t)$$

The numerical solutions obtained using RK4 are compared with these analytical expressions for both position and velocity.

The absolute errors in position and velocity are also calculated and plotted to examine the accuracy of the numerical method.

## 3. Phase-Space Analysis

The phase-space trajectory is obtained by plotting velocity against position.

For an ideal simple harmonic oscillator, the phase-space trajectory forms a closed elliptical curve, showing the periodic exchange between kinetic and potential energy.

## 4. Energy Conservation

The kinetic and potential energies are calculated using

$$K = \frac{1}{2}mv^2$$

$$V = \frac{1}{2}kx^2$$

The total mechanical energy is

$$E = K + V$$

The variation of kinetic, potential, and total energy with time is plotted. The relative energy error is also calculated to examine how well the numerical solution preserves energy during the simulation.

## 5. Effect of Angular Frequency

The oscillator is simulated for different values of angular frequency.

The resulting position–time graphs are compared to observe how changing the angular frequency affects the period of oscillation.

The theoretical time period is given by

$$T = \frac{2\pi}{\omega}$$

## 6. Damped Harmonic Oscillator

The model is extended to include a damping term:

$$\frac{d^2x}{dt^2} + 2\beta\frac{dx}{dt} + \omega_0^2x = 0$$

Three damping conditions are studied:

- **Underdamped ($\beta < \omega_0$):** The oscillator continues to oscillate with decreasing amplitude.
- **Critically damped ($\beta = \omega_0$):** The oscillator returns to equilibrium without oscillating, in the shortest time possible.
- **Overdamped ($\beta > \omega_0$):** The oscillator returns to equilibrium without oscillating, but more slowly than in the critically damped case.

The displacement and mechanical energy are plotted to observe the effects of damping.

## 7. Driven Harmonic Oscillator

An external periodic driving force is introduced:

$$\frac{d^2x}{dt^2} + 2\beta\frac{dx}{dt} + \omega_0^2x = F_0\cos(\Omega t)$$

where $F_0$ is the driving force amplitude per unit mass and $\Omega$ is the driving angular frequency.

The position of the oscillator is calculated as a function of time, and an animation is generated to visualise its motion under the external driving force.

## 8. Resonance

The response of the driven oscillator is studied by varying the driving frequency $\Omega$.

The theoretical steady-state amplitude is

$$A(\Omega) = \frac{F_0}{\sqrt{(\omega_0^2 - \Omega^2)^2 + (2\beta\Omega)^2}}$$

The numerical amplitudes are estimated from the steady-state part of each simulation and compared with the theoretical amplitude to examine the resonance behaviour of the driven oscillator.

## Tools and Libraries

- Python
- NumPy – numerical calculations and array operations
- Matplotlib – plotting and visualisation
- Matplotlib Animation – animation of oscillator motion

## Project Structure

```text
Simple-Harmonic-Oscillator/
│
├── SHO.ipynb
├── SHO_animation.gif
├── Driven_SHO_animation.gif
└── README.md
``` 

## What I Explored

Through this project, I worked on:

- Implementing the RK4 numerical integration method.
- Solving second-order differential equations as systems of first-order equations.
- Comparing numerical and analytical solutions.
- Studying numerical errors and energy conservation.
- Understanding phase-space trajectories.
- Investigating underdamped, critically damped and overdamped motion.
- Exploring forced oscillations and resonance.
