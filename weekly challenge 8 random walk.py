import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Weekly Challenge 8: Random Walk
# Author: Ing. Arturo Javier Borbon Rojas

# --- 1. Calculate the entire trajectory first ---
ax = np.random.randint(0, 11)
ay = np.random.randint(0, 11)

#options = [+1, -1]
options = np.random.randint(0,11)
historial_x = [ax]
historial_y = [ay]

curr_x = ax
curr_y = ay

# Increase to 50 steps to see a good walk
pasos_totales = 50 
for _ in range(pasos_totales):
    curr_x += np.random.choice(options)
    curr_y += np.random.choice(options)
    historial_x.append(curr_x)
    historial_y.append(curr_y)

# --- 2. Prepare the "canvas" (Figure) ---
fig, axis = plt.subplots(figsize=(6, 6))

# Calculate the graph limits based on how far the point reached
axis.set_xlim(min(historial_x) - 2, max(historial_x) + 2)
axis.set_ylim(min(historial_y) - 2, max(historial_y) + 2)
axis.set_title("Animation: Random Walk")
axis.grid(True)

# Draw the starting point (red)
axis.scatter(ax, ay, color="red", s=100, zorder=5, label="Start")
axis.legend()


# Initialize two empty objects: the trail line and the moving point (blue)
linea_rastro, = axis.plot([], [], color="gray", linestyle="--", alpha=0.7)
punto_actual, = axis.plot([], [], marker="o", color="blue", markersize=10, label="End")

# --- 3. Create the animation function (Updates every frame) ---
def actualizar(frame):
    # Draw the line from the start to the current step (the frame)
    linea_rastro.set_data(historial_x[:frame+1], historial_y[:frame+1])
    
    # Draw the blue point exactly at the coordinate of this frame
    punto_actual.set_data([historial_x[frame]], [historial_y[frame]])
    
    return linea_rastro, punto_actual

# --- 4. Launch the animation ---
# interval=100 means there are 100 milliseconds between each frame (speed)
ani = animation.FuncAnimation(
    fig, 
    actualizar, 
    frames=len(historial_x), 
    interval=100, 
    blit=True,
    repeat=False # Change to True if you want the animation to restart when finished
)

plt.show()