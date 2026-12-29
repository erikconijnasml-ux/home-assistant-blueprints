import math
import time
import matplotlib.pyplot as plt

# Input values
start_brightness = 1
end_brightness = 254
range_brightness = end_brightness - start_brightness
sunrise_duration_min = 30
sunrise_duration_sec = sunrise_duration_min * 60
start_mired = 400  # Example value for max mireds
end_mired = 153  # Example value for min mireds
tick_time = 50  # Time between updates in seconds (5-minute intervals)
print("sunrise_duration_sec", sunrise_duration_sec)
# Simulated timestamps
getup_time_stamp = (
    time.time() + sunrise_duration_sec
)  # Wake-up time (now + sunrise duration)
sunrise_start_time = getup_time_stamp - sunrise_duration_sec  # Start of sunrise effect


# Function to calculate current_brightness using DALI logarithmic dimming curve
def calculate_brightness(now_time):
    elapsed_time = now_time - sunrise_start_time
    level = (
        elapsed_time / sunrise_duration_sec
    ) * 254  # Map elapsed time to DALI levels (0 to 254)
    return int(
        start_brightness + (range_brightness * ((10 ** (level / 254)) - 1) / (10 - 1))
    )


def calculate_brightness2(now_time):
    elapsed_time = now_time - sunrise_start_time
    level = (
        elapsed_time / sunrise_duration_sec
    ) * 254  # Map elapsed time to DALI levels (0 to 254)
    return int(start_brightness + (range_brightness * (10 ** ((level - 254) / 254))))


def calculate_brightness3(now_time):
    elapsed_time = now_time - sunrise_start_time
    level = (
        elapsed_time / sunrise_duration_sec
    ) * range_brightness + start_brightness  # Map elapsed time to DALI levels (0 to 254)
    brightness = 0.1 * 10 ** (
        ((level - 1) / (253)) * 3
    )  # DALI brightness level (0 to 254)
    norm_brightness = math.ceil(brightness / 100 * (range_brightness + 1))
    print(
        f"{elapsed_time}\t{int(level)}\t{brightness:.1f}\t{norm_brightness:.1f}"
    )  # Print brightness table

    return norm_brightness


# Function to calculate current_color_temp_kelvin
def calculate_color_temp(now_time):
    elapsed_time = now_time - sunrise_start_time
    temp = int(
        1000000
        / (
            start_mired
            - ((start_mired - end_mired) * (elapsed_time / sunrise_duration_sec))
        )
    )
    print(
        f"Elapsed Time: {elapsed_time:.1f} s, Color Temp: {temp} K"
    )  # Print color temperature table
    return temp


# Simulate the loop and collect data for plotting
time_values = []
brightness_values = []

now_time = sunrise_start_time
elapsed_time = 0
while now_time <= getup_time_stamp:
    current_brightness = calculate_brightness3(now_time)
    time_values.append(elapsed_time)
    brightness_values.append(current_brightness)
    calculate_color_temp(
        now_time
    )  # Call to calculate color temperature (not used in plotting)

    now_time += tick_time  # Increment time by tick_time
    elapsed_time += tick_time  # Increment elapsed time

# Plot the brightness over time
plt.figure(figsize=(10, 6))
plt.plot(time_values, brightness_values, marker="o", label="Brightness")
plt.title("Brightness Over Time (DALI Logarithmic Curve)")
plt.xlabel("Time (s)")
plt.ylabel("Brightness")
plt.grid(True)
plt.legend()
plt.show()
