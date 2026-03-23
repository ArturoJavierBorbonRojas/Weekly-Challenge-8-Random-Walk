# Weekly-Challenge-8-Random-Walk
For Week 8, I explored a fundamental concept in probability, physics, and Artificial Intelligence: the Random Walk.

# 🚶‍♂️ Week 8: Random Walk Simulation (Animated)

## 📖 Description
For Week 8, I explored a fundamental concept in probability, physics, and Artificial Intelligence: the **Random Walk** (Caminata Aleatoria). 

A random walk is a stochastic process that describes a path consisting of a succession of random steps. In the context of AI and Machine Learning, this concept is the foundation of **Markov Chains** and the exploration phase in **Reinforcement Learning** (e.g., how an agent initially explores an environment to find rewards).

## ⚙️ How it works
Instead of just printing numbers to a console, I built a 2D animated simulation using Python.
1. **The Starting Point:** The agent is placed at a random $(x, y)$ coordinate.
2. **The Logic:** In each step, the agent randomly chooses to move $+1$ or $-1$ on both the X and Y axes.
3. **The History:** The entire trajectory is saved in memory (`historial_x`, `historial_y`).
4. **The Animation:** Using `matplotlib.animation.FuncAnimation`, the script updates the plot frame by frame, creating a fluid animation of the agent's path.

## 🚀 Complexity Analysis
* **Time Complexity:** $O(S)$ where $S$ is the number of total steps (50 in this simulation). The animation rendering depends on the frame rate and total frames.
* **Space Complexity:** $O(S)$ because we must store the $x$ and $y$ coordinates of every step taken to draw the continuous trail.

## 💻 Code Snippet (Animation Logic)
```python
def actualizar(frame):
    # Draw the line from the start to the current step
    linea_rastro.set_data(historial_x[:frame+1], historial_y[:frame+1])
    # Update the current position of the agent
    punto_actual.set_data([historial_x[frame]], [historial_y[frame]])
    return linea_rastro, punto_actual

Dependencies
Python 3.14

NumPy

Matplotlib (specifically pyplot and animation)
