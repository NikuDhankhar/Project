import numpy as np
import matplotlib.pyplot as plt

def double_pendulum(M1, M2, L1, L2, theta1, theta2, t, om1, om2, g=9.81):
    dt = t[1] - t[0]
    N = len(t)
    theta1_arr = np.zeros(N)
    theta2_arr = np.zeros(N)
    om1_arr = np.zeros(N)
    om2_arr = np.zeros(N)
    theta1_arr[0] = theta1
    theta2_arr[0] = theta2
    om1_arr[0] = om1
    om2_arr[0] = om2

    for i in range(1,N):
        num1 = -g*(2*M1 + M2)*np.sin(theta1)
        num2 = -M2*g*np.sin(theta1 - 2*theta2)
        num3 = -2*np.sin(theta1 - theta2)*M2
        num4 = om2**2*L2 + om1**2*L1*np.cos(theta1 - theta2)
        den = L1*(2*M1 + M2 - M2*np.cos(2*theta1 - 2*theta2))
        alpha1 = (num1 + num2 + num3*num4) / den

        num1 = 2*np.sin(theta1 - theta2)
        num2 = om1**2*L1*(M1 + M2)
        num3 = g*(M1 + M2)*np.cos(theta1)
        num4 = om2**2*L2*M2*np.cos(theta1 - theta2)
        den = L2*(2*M1 + M2 - M2*np.cos(2*theta1 - 2*theta2))
        alpha2 = (num1*(num2 + num3 + num4)) / den

        om1 += alpha1 * dt
        om2 += alpha2 * dt
        theta1 += om1 * dt
        theta2 += om2 * dt

        theta1_arr[i] = theta1
        theta2_arr[i] = theta2
        om1_arr[i] = om1
        om2_arr[i] = om2    

    return theta1_arr, theta2_arr, om1_arr, om2_arr
def plot_pendulum(t, theta1, theta2, L1, L2):
    x1 = L1 * np.sin(theta1)
    y1 = -L1 * np.cos(theta1)
    x2 = x1 + L2 * np.sin(theta2)
    y2 = y1 - L2 * np.cos(theta2)

    plt.figure(figsize=(8, 8))
    plt.plot([0, x1[0]], [0, y1[0]], 'k-', lw=2)
    plt.plot([x1[0], x2[0]], [y1[0], y2[0]], 'k-', lw=2)
    plt.plot(x1[0], y1[0], 'ro', markersize=10)
    plt.plot(x2[0], y2[0], 'bo', markersize=10)
    plt.xlim(-L1-L2-0.5, L1+L2+0.5)
    plt.ylim(-L1-L2-0.5, L1+L2+0.5)
    plt.gca().set_aspect('equal', adjustable='box')
    plt.title('Double Pendulum at t=0s')
    plt.grid()
    plt.show()

    for i in range(1, len(t), max(1, len(t)//100)):
        plt.clf()
        plt.plot([0, x1[i]], [0, y1[i]], 'k-', lw=2)
        plt.plot([x1[i], x2[i]], [y1[i], y2[i]], 'k-', lw=2)
        plt.plot(x1[i], y1[i], 'ro', markersize=10)
        plt.plot(x2[i], y2[i], 'bo', markersize=10)
        plt.xlim(-L1-L2-0.5, L1+L2+0.5)
        plt.ylim(-L1-L2-0.5, L1+L2+0.5)
        plt.gca().set_aspect('equal', adjustable='box')
        plt.title(f'Double Pendulum at t={t[i]:.2f}s')
        plt.grid()
        plt.pause(0.05)

    plt.show()
#show path traced by pendulum bobs
def plot_trace(t, theta1, theta2, L1, L2):
    x1 = L1 * np.sin(theta1)
    y1 = -L1 * np.cos(theta1)
    x2 = x1 + L2 * np.sin(theta2)
    y2 = y1 - L2 * np.cos(theta2)

    plt.figure(figsize=(8, 8))
    plt.plot(x1, y1, 'r-', label='Bob 1 Path')
    plt.plot(x2, y2, 'b-', label='Bob 2 Path')
    plt.xlim(-L1-L2-0.5, L1+L2+0.5)
    plt.ylim(-L1-L2-0.5, L1+L2+0.5)
    plt.gca().set_aspect('equal', adjustable='box')
    plt.title('Trace of Double Pendulum Bobs')
    plt.xlabel('X Position (m)')
    plt.ylabel('Y Position (m)')
    plt.grid()
    plt.legend()
    plt.show()
    

# Parameters
M1 = 1.0  # Mass of first pendulum bob (kg) 
M2 = 1.0  # Mass of second pendulum bob (kg)
L1 = 1.0  # Length of first pendulum rod (m)
L2 = 1.0  # Length of second pendulum rod (m)
theta1 = np.pi/4  # Initial angle of first pendulum (radians)
theta2 = np.pi/4  # Initial angle of second pendulum (radians)
t = np.linspace(0, 10, 1000)  # Time array (0 to 10 seconds)
om1 = 0.0  # Initial angular velocity of first pendulum (rad/s)
om2 = 0.0  # Initial angular velocity of second pendulum (rad/s)

theta1_arr, theta2_arr, om1_arr, om2_arr = double_pendulum(M1, M2, L1, L2, theta1, theta2, t, om1, om2)
plot_pendulum(t, theta1_arr, theta2_arr, L1, L2)    


