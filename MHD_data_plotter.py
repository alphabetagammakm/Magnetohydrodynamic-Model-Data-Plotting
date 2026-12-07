import numpy as np
import matplotlib.pyplot as plt

# Constants
L = 0.160 # Graphite electrode length (160 mm)
w = 0.035 # Channel width between parallel electrodes (35 mm)
h = 0.004 # Total fluid height / channel depth (4 mm)
B = 0.02 # N52 magnetic flux density inside channel (Tesla)
mu = 0.00108 # Dynamic viscosity of the fluid matrix (Pa*s)

I_measured = 0.682 # Value changes based on current measurement at each salinity level

# Calculate uniform current density: J = Total Current / Cross-Sectional Area
J = I_measured / (L * h)

# Define a spatial grid across the fluid depth profile from floor (0) to surface (h)
z_layers = np.linspace(0, h, 100)

# Calculate the local horizontal velocity profile v(z) via analytical integration
# Boundary Conditions: No-slip at z=0, Zero-shear (max velocity) at z=h
local_velocities = (J * B / mu) * (h * z_layers - (z_layers**2 / 2))

# Calculate exact macroscopic mean velocity via the closed-form definite integral
mean_velocity = (J * B * (h**2)) / (3 * mu)

# Graphing function
plt.figure(figsize=(7, 4.5))

# Convert velocities to cm/s and depth positions to mm for clean graphing
plt.plot(local_velocities * 100, z_layers * 1000,
         label=f'Ideal Profile (I = {I_measured} A)', color='blue', linewidth=2)

plt.axvline(mean_velocity * 100, color='red', linestyle='--',
            label=f'Mean Velocity: {mean_velocity*100:.2f} cm/s')

# Graphic boundaries, formatting, and structural labels
plt.title('MHD Velocity Profile', fontsize=12, fontweight='bold')
plt.xlabel('Fluid Velocity (cm/s)', fontsize=10)
plt.ylabel('Vertical Distance from Channel Floor (mm)', fontsize=10)
plt.ylim(0, h * 1000)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(loc='lower right')
plt.tight_layout()
plt.show()

# Print outputs for direct data-table logging
print(f"--- Analytical Baseline Computation Complete ---")
print(f"Calculated Current Density (J): {J:.2f} A/m^2")
print(f"Ideal Mean Velocity (v_mean): {mean_velocity * 100:.2f} cm/s")
print(f"Ideal Surface Velocity (z=h): {local_velocities[-1] * 100:.2f} cm/s")