import pandas as pd
import matplotlib.pyplot as plt

# Load data from text file
data = pd.read_csv('finaloutput.txt')

# Print column names and first few rows for debugging
print("altitude",data.columns)
print("Temperature",data.columns)
print("Pressure", data.columns)

# Extract data for plotting
altitude = data['altitude']
temperature = data['Temperature']
pressure = data['Pressure']

# Create a figure and axis
fig, ax1 = plt.subplots()

# Plot temperature on the left y-axis
ax1.set_xlabel('Altitude (m)')
ax1.set_ylabel('Temperature (*C)', color='tab:red')
ax1.plot(altitude, temperature, 'r-o', label='Temperature')
ax1.tick_params(axis='y', labelcolor='tab:red')

# Create a second y-axis to plot pressure
ax2 = ax1.twinx()
ax2.set_ylabel('Pressure (Pa)', color='tab:blue')
ax2.plot(altitude, pressure, 'b-s', label='Pressure')
ax2.tick_params(axis='y', labelcolor='tab:blue')

# Title and grid
plt.title('Temperature and Pressure vs Altitude')
ax1.grid(True)

# Add legends
ax1.legend(loc='upper left')
ax2.legend(loc='upper right')

# Show plot
plt.show()
