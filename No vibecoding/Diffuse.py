import numpy as np
from Materials import material_properties
from Fuels import fuel_properties


def diffusion_1D(material, fuel='hydrazine', duration=15, plate_len=1.0, initial_temp=25.0,
                 thickness=0.01, exposure_area=0.05, pixels_to_heat=10000, 
                 h=2000):

    # === Material properties ===
    props = material_properties[material]
    k = props['thermal_conductivity']
    ρ = props['density']
    cp = props['specific_heat']
    P = props['fusion_point']
    ε = props['emissivity']
    α = k / (ρ * cp)

    σ = 5.670374419e-8  # Stefan–Boltzmann constant
    T_env_K = 25 + 273.15  # Ambient temperature in Kelvin

    # === Grid setup ===
    dx = plate_len / (pixels_to_heat - 1)
    x = np.linspace(0, plate_len, pixels_to_heat)

    dt = 0.5 * dx**2 / α
    n_steps = max(1, int(duration / dt))
    dt = duration / n_steps
    print(f"Time step: dt = {dt:.2e} s, Total steps: n_steps = {n_steps}")

    # === Initial temperature ===
    u = np.ones(pixels_to_heat) * initial_temp
    max_temp_history = []

    # === Fuel heat flux (realistic) ===
    propsf = fuel_properties[fuel]
    Hc = propsf["heat_of_combustion"]
    Mdot = propsf['mass_flow_rate']
    total_power = Hc * Mdot * 0.15  # convert to heat
    heat_flux = total_power / exposure_area  # W/m²

    # === Distribute heat over surface pixels ===
    pixels_for_input = 10
    area_per_pixel = exposure_area / pixels_for_input
    pixel_volume = dx * thickness * 1.0  # depth = 1m
    pixel_mass = pixel_volume * ρ

    melt_time = None

    for t in range(n_steps):
        # === 1. Apply heat input as flux (W/m² * dt) over multiple surface pixels ===
        energy_input_per_pixel = heat_flux * area_per_pixel * dt
        temp_increase = energy_input_per_pixel / (pixel_mass * cp)
        for i in range(pixels_for_input):
            u[i] += temp_increase

        # === 2. Diffusion step ===
        u_new = u.copy()
        u_new[1:-1] = u[1:-1] + α * dt / dx**2 * (u[2:] - 2*u[1:-1] + u[:-2])
        u_new[-1] = u_new[-2]  # Insulated boundary

        # === 3. Radiative loss applied to same surface region ===
        for i in range(pixels_for_input):
            T_surface_K = u_new[i] + 273.15
            q_rad = ε * σ * (T_surface_K**4 - T_env_K**4) * area_per_pixel
            E_loss_rad = q_rad * dt
            delta_T_rad = E_loss_rad / (pixel_mass * cp)
            u_new[i] -= delta_T_rad

        # === 4. Store and check melt ===
        u = u_new
        max_temp = np.max(u)
        max_temp_history.append(max_temp)

        if t % 1000 == 0:
            print(f"Step {t}/{n_steps}: Max temp = {max_temp:.2f} °C")

        if melt_time is None and max_temp > P:
            melt_time = t * dt
            print(f"🔥 Melting occurs at {max_temp:.2f} °C, step {t}/{n_steps}")

    print(f"✅ Final max temperature: {np.max(max_temp_history):.2f} °C")
    return u, max_temp_history, duration, melt_time
