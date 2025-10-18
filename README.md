# Temperature_logger-Python-Journey-P1
The temperature_logger.py Command Line tool program is intended to log simulated or UART transferred temperature samples at fixed intervals

Data is saved to CSV in the format:
timestamp_iso,t_ms,temp_c

⚙️ CLI Arguments
Argument	Default	Description
--outfile PATH	required	Output CSV file path
--interval FLOAT	0.5	Sampling interval (s)
--duration FLOAT	60	Total duration (s)
--source {sim,uart}	sim	Data source
--baseline FLOAT	25.0	Base temp (°C)
--drift FLOAT	0.002	Drift (°C/s)
--noise FLOAT	0.15	Noise std dev
--seed INT	—	Random seed
--port STR	—	UART port
--baud INT	115200	UART baud rate

 Example (Simulated Mode)
python temperature_logger.py --duration 10 --interval 0.2 --seed 7 --outfile sample_data/data_example.csv

Console Output (example):
[logger] Writing to: sample_data/data_example.csv
[logger] Mode: sim | interval: 0.2s | duration: 10.0s
[logger] t=  1.00s  temp= 25.13 °C
[logger] Done. Samples written: ~50

Notes
Uses time.perf_counter() for precise scheduling (no drift).
Writes CSV header automatically if file is empty.
Currently supports simulated mode only.
Ensure file path exists, or logging will not occur.
