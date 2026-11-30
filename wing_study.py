air_density = 1.225       # kg/m³
wing_area = 0.30          # m²
speed = 20                # m/s
lift_coefficient = -1.0   # Negative lift points down
drag_coefficient = 0.10

dynamic_pressure = 0.5 * air_density * speed**2
downforce = -dynamic_pressure * wing_area * lift_coefficient
drag = dynamic_pressure * wing_area * drag_coefficient

print(f"Downforce: {downforce:.2f} N")
print(f"Drag: {drag:.2f} N")
