"""
This script refreshes the inventory. RUN after restocking and placing all the components in their respected grids.
"""
import json

inventory_file_path = r"C:\git\ADML\team3_me500\Summer2025\inventory.json" #starts at bottom left ends top right


def main():
    #read file get data
    with open(inventory_file_path, 'r') as f:
        data = json.load(f)
    for key, _ in data.items():
        data[key] = [] #clear each list

    #write cleared list onto file to refresh the inventory after refilling all the slots
    with open(inventory_file_path, 'w') as f:
        data = json.dump(data,f)

    print("Inventory Reset!")
main()