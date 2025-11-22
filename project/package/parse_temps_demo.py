#! /usr/bin/env python3

import sys
from parse_temps import parse_raw_temps
from interpolation import write_interpolation
from least_squares_approximation import least_squares_fit

def main():
    """
    This main function serves as the driver for the demo. Such functions
    are not required in Python. However, we want to prevent unnecessary module
    level (i.e., global) variables.
    """

    if len(sys.argv) != 2:
        print("Usage: python main.py <temperature_file>")
        sys.exit(1)

    file_path = sys.argv[1]

    with open(file_path, "r") as temps_file:
        parsed = list(parse_raw_temps(temps_file))

    print(f"\n--- Output for {file_path} ---")

    # ----------------------------------------------------------------------
    # Split Data, but Better!
    # ----------------------------------------------------------------------
    times = []
    core_data = [[] for _ in range(4)]
    for time, raw_core_data in parsed:
        times.append(time)
        for core_idx, reading in enumerate(raw_core_data):
            core_data[core_idx].append(reading)

    # ----------------------------------------------------------------------
    # Generating piecewise linear interpolation  and least squares 
    # approximation output files
    # ----------------------------------------------------------------------
    for core_idx, core_readings in enumerate(core_data):
        write_interpolation(core_readings, times, core_idx)
        b, m = least_squares_fit(times, core_readings)
        filename = f"core_{core_idx}_interpolation.txt"
        with open(filename, "a") as f:
            f.write(f"{times[0]:>6.0f} <= x <= {times[-1]:>7.0f} ; "
                f"y = {b:>10.4f} + {m:>10.4f} x ; least squares approximation\n")

    # ----------------------------------------------------------------------
    # Outputting in a table format
    # ----------------------------------------------------------------------
    print("\nFormatted Table:")
    print("Time (sec)\tCore 0\tCore 1\tCore 2\tCore 3")
    for time, *temps in zip(times, *core_data):
        print(f"{time:<10}\t{temps[0]:<6}\t{temps[1]:<6}\t{temps[2]:<6}\t{temps[3]:<6}")

if __name__ == "__main__":
    main()