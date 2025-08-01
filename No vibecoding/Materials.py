material_properties = {
    "aluminum": {
        "specific_heat": 897,
        "thermal_conductivity": 237,
        "fusion_point": 660.3,
        "density": 2700,
        "emissivity": 0.04  # very reflective
    },
    "copper": {
        "specific_heat": 385,
        "thermal_conductivity": 401,
        "fusion_point": 1085,
        "density": 8960,
        "emissivity": 0.03  # very low for polished copper
    },
    "steel (carbon)": {
        "specific_heat": 466,
        "thermal_conductivity": 50,
        "fusion_point": 1370,
        "density": 7850,
        "emissivity": 0.8  # oxidized
    },
    "wood (oak)": {
        "specific_heat": 2000,
        "thermal_conductivity": 0.17,
        "fusion_point": None,
        "density": 700,
        "emissivity": 0.9
    },
    "graphite": {
        "specific_heat": 710,
        "thermal_conductivity": 150,
        "fusion_point": 3650,
        "density": 2200,
        "emissivity": 0.8  # high; depends on purity/surface
    },
    "diamond": {
        "specific_heat": 509,
        "thermal_conductivity": 2200,
        "fusion_point": 3640,
        "density": 3510,
        "emissivity": 0.02  # crystalline diamond reflects well
    },
    "diamond900": {
        "specific_heat": 509,
        "thermal_conductivity": 5000,
        "fusion_point": 3640,
        "density": 3510,
        "emissivity": 0.02
    },
    "Mar-M247": {
        "specific_heat": 46,
        "thermal_conductivity": 70,
        "fusion_point": 1315,
        "density": 8100,
        "emissivity": 0.3  # nickel-based superalloy (rough estimate)
    },
    "Inconel 718": {
        "specific_heat": 44,
        "thermal_conductivity": 11.4,
        "fusion_point": 1260,
        "density": 8190,
        "emissivity": 0.4  # rough oxidized estimate
    },
    "Haynes 282": {
        "specific_heat": 46,
        "thermal_conductivity": 20,
        "fusion_point": 1330,
        "density": 7970,
        "emissivity": 0.4
    },
    "silver": {
        "specific_heat": 235,
        "thermal_conductivity": 360,
        "fusion_point": 961.8,
        "density": 10490,
        "emissivity": 0.02  # very reflective
    },
    "Hastelloy X": {
        "specific_heat": 50,
        "thermal_conductivity": 22.1,
        "fusion_point": 1355,
        "density": 8220,
        "emissivity": 0.3
    }
}
