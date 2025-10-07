from typing import List
import os

def write_interpolation(core_readings: List[float], time_stamps: List[float],
                        core_index: int, output_dir: str = ".") -> None:
    """
    Writes piecewise linear interpolation segments for one core to a file.

    Args: 
        core_readings: List of temperature readings for one core.

        time_stamps: corresponding time stamps of the temperature readings.
        
        core_index: index of the core (to be used in the filename).
        
        output_dir: directory to save the output files.
    """

    filename = os.path.join(output_dir, f"core_{core_index}_interpolation.txt")
    with open(filename, "w") as f:
        for k in range(len(core_readings) - 1):
            x_k = time_stamps[k]
            x_k1 = time_stamps [k + 1]
            y_k = core_readings[k]
            y_k1 = core_readings[k + 1]

            m = (y_k1 - y_k) / (x_k1 - x_k)
            b = (y_k -m * x_k)

            f.write(f"{x_k:>6.0f} <= x <= {x_k1:>7.0f} ; y = {b:>10.4f} + {m:>10.4f} x ; interpolation\n")