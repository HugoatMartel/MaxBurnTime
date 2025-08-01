from Fuels import fuel_properties
# from Data import geometry
def heat_input(fuel = 'Hydrazine'):
    
    # Get fuel properties
    props = fuel_properties[fuel]
    Hc = props["heat_of_combustion"]
    Mdot = props['mass_flow_rate']

    Energy_output = Hc*Mdot # Total reaction heat output, in J/s or W
    heat_total_output = Energy_output*0.15 # fraction of the energy converted to heat J/s

    # Pixel Area 
    heat_transferred = heat_total_output * (0.002/20)      # Fraction of the heat transferred to a pixel

    return heat_transferred

    