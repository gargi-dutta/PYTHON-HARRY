import os

# Specify the directory path
path = "."  # Current directory

# Get all files and folders in the directory
contents = os.listdir(path)

# Print each item
for item in contents:
    print(item)