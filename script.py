import json
import csv
import sys

def process_data(input_file, output_file):
    processed_data = []
    try:
        with open(input_file, 'r') as csvfile:
            reader = csv.reader(csvfile)
            for row in reader:
                if len(row) >= 2:
                    try:
                        time_val = float(row[0])
                        volt_val = float(row[1])
                        if 0 <= volt_val <= 5.0:
                            processed_data.append({"t": time_val, "v": volt_val})
                    except ValueError:
                        continue
        with open(output_file, 'w') as jsonfile:
            json.dump(processed_data, jsonfile, indent=4)
        print(f"Success! Data saved to {output_file}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) == 3:
        process_data(sys.argv[1], sys.argv[2])
    else:
        print("Usage: python script.py <input_file.csv> <output_file.json>")
