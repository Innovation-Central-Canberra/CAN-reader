#!/usr/bin/env python3
from asammdf import MDF


print("IR1835 Python Test Application Started")

# Read mdf file
try:
    obd2_data = MDF("mercedes.mf4")
except Exception as e:
    print(f"Error loading file: {e}")

#  Basic file information
print(f"File version: {obd2_data.version}")
print(f"Number of groups: {len(obd2_data.groups)}")
print(f"Start time: {obd2_data.start_time}")

# # List all available channels
# print("\nAvailable channels:")w
# for channel in obd2_data.channels_db:
#     print(f" {channel}")

# Read multiple channels, plot the available ones and note the unavailable ones
channels = ["STEER_RATE", "EngineRPM"]
signals = {}
for channel in channels:
    if channel in obd2_data.channels_db:
        signals[channel] = obd2_data.get(channel)
        print(f"Channel {channel} data:\n")
        print(signals[channel])
    else:
        print(f"Channel {channel} not found")



print("Test completed - Application finished successfully")
