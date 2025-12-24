import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D


def lorenz(t, state, sigma, rho, beta):

    X, Y, Z = state
    dXdt = sigma * (Y - X)
    dYdt = rho * X - X * Z - Y
    dZdt = X * Y - beta * Z
    return [dXdt, dYdt, dZdt]

def solve_lorenz(sigma, rho, beta,
                 initial_state, t_span, t_steps):

    t_eval = np.linspace(t_span[0], t_span[1], t_steps)
    solution = solve_ivp(lorenz, t_span, initial_state, args=(sigma, rho, beta),
                         t_eval=t_eval, method='RK45')

    return solution.t, solution.y


R1 = R2 = 100 * 1e3
R3 = 35.7 * 1e3
R4 = 10 * 1e3
R5 = 1 * 1e6
R6 = 10 * 1e3
R7 = 374 * 1e3
C = 0.1 * 1e-6


sigma = 1/(R1 * C)
rho = 1/(R3 * C)
beta = 1/(R7 * C)
initial_state = [1, 1, 1]
t_span = [0, 5]
t_steps = 5000

# Solve the Lorenz system
t, sol = solve_lorenz(sigma, rho, beta, initial_state, t_span, t_steps)
X, Y, Z = sol

# Plotting the results
fig = plt.figure(figsize=(10, 6))
ax = fig.add_subplot(projection='3d')
ax.plot(sol[0], sol[1], sol[2], lw=0.5)
ax.set_title("Lorenz Attractor")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")


fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.set_xlim3d([np.min(X), np.max(X)])
ax.set_ylim3d([np.min(Y), np.max(Y)])
ax.set_zlim3d([np.min(Z), np.max(Z)])
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('Lorenz System Trajectory')


line, = ax.plot([], [], [], lw=2)
point, = ax.plot([], [], [], 'ro')

def update(num):
    line.set_data(X[:num], Y[:num])
    line.set_3d_properties(Z[:num])
    point.set_data(X[num], Y[num])
    point.set_3d_properties(Z[num])
    return line, point

ani = FuncAnimation(fig, update, frames=len(t), interval=1, blit=True)

plt.show()
