import numpy as np
import matplotlib.pyplot as plt
from Diffuse import diffusion_1D
from Materials import material_properties

materials = ['copper','aluminum','graphite','diamond']
fuel = 'gaul_nos'
input_duration = 5

plt.figure(figsize=(10, 5))

for material in materials:
    final_temp, max_temps, actual_duration, melt_time = diffusion_1D(
        material=material,
        fuel=fuel,
        duration=input_duration
    )

    time = np.linspace(0, actual_duration, len(max_temps))
    fusion_point = material_properties[material]['fusion_point']
    
    # Plot curve
    line, = plt.plot(time, max_temps, label=material.capitalize())
    color = line.get_color()

    # Plot melting marker if melted
    if melt_time is not None:
        # Interpolate temperature at melt_time if needed
        melt_index = int(melt_time / actual_duration * len(max_temps))
        melt_temp = max_temps[melt_index]
        
        plt.plot(melt_time, melt_temp, marker='o', color=color, markersize=8)
        plt.text(melt_time, melt_temp + 20, f'{melt_time:.2f}s',
                 color=color, fontsize=8, ha='center', va='bottom')

plt.xlabel('Time (seconds)')
plt.ylabel('Maximum Temperature (°C)')
plt.title(f'Heating of Materials ({fuel})')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
