import argparse
import pathlib
import os
import time 
import datetime
import math
import random

def append_csv_row(file: str, timestamp_iso: str, t_ms: float, temp_c: float):


    with open(file, "a") as fie:

        fie.write(f"\n{timestamp_iso}, {t_ms}, {temp_c:.2f}")
        #print(f"\n{imestamp_iso}, {t_ms:.4f}, {temp_c:.2f}", end='')
                  

parser = argparse.ArgumentParser() # declare parser variable

parser.add_argument('--outfile', type= pathlib.Path,   help='name of the file to be written into')  # optional argueuments to add prerunning the logger
parser.add_argument('--interval', type=float, help=" the time each interval takes")
parser.add_argument('--duration', type=float, help="actual duration of program")
parser.add_argument('--source', type=str, nargs='?', const=1, default='sim')
parser.add_argument('--baseline', type=float,nargs='?', default= 25.0)
parser.add_argument('--seed', type=int, help=" The seed of the simulated data")
parser.add_argument('--drift',type=float, help='temperature per second C/s',default=.002)
parser.add_argument('--noise', type=float,help='noise of simulated data', default=.002)
parser.add_argument('--port',type=str,help='Actual COM port of the UART')
parser.add_argument('--baud',type=int,help='the actual buad rate of the UART protocal')

logger = parser.parse_args() # parse (splits ) all the optional arguements  intp argument calls
                           # like "  --name whatever " puts whatever in name 
                           
print(f"Output path: {logger.outfile}\n")
print(f"Mode: {logger.source}\n")

nofile = 0
isempty = False
if logger.outfile:
    aff = str(logger.outfile) # get actual file (labeled af ) from path
    af = aff.split("\\")
    if aff != af:
        af = af[-1]
    try: 
        with open(af) as file: # try to open the file just to see if it exists
            firstline = file.read()
            if firstline == "": # if its empty 
                print("fdd")
                isempty = True # flag to write header later
            else:
                isempty = False
    except FileNotFoundError:
        print(f"{af} either has a typo or does not exist")

try: # if file path specified, set af to that
    jc = af

except NameError:
    print("no file path specified")
    nofile = 0


if isempty == True: # or user did not add path to file or file is empty, write header
    print("wrd")
    with open(af, "a") as fie:
        fie.write("timestamp_iso, t_ms, temp_c")



if logger.duration == None: # default duration
    logger.duration = 3
    durations = logger.duration
else:
    durations = int(logger.duration)


if logger.seed != None:  # if thers a seed set it on simulation
    random.seed(logger.seed)

if logger.interval != None:
    interval = logger.interval  # interval in seconds
else:
    interval = 0.5  # default interval

if logger.source != "sim" or logger.source != "uart":
    logger.source = "sim"

sample_ms = []
time_elapsed = 0
temperature_simulated = 0
t_ms = 0
samples = 0
space = " " * 30
last_sec = -1

try:
    with open(af) as fie:
        pass
    for i in reversed(range(1)):
        print(f"\r[logger] Writing to: {af} at {interval} intervals in {i+1}" + space, end='')
        time.sleep(1)

    print(f"\r[logger] Mode:{logger.source} | interval: {interval}s | duration: {durations}s" + space,end='')   
    start = time.perf_counter() # the absolute session start (a fixed anchor).
    next_tick = start # the ideal time of the next sample on a perfect timeline (start + n·interval).
    duration = 1
    while duration < durations + 1: # start of durrations 
            
            now = time.perf_counter()  # align the tick of the clock freeuquency we are going
            align_tick = next_tick - now
            if align_tick > 0:
                time.sleep(align_tick)

            # Ideal  Response time
            tick_time = next_tick # Response time when your tick is supposed to start 
            actual = time.perf_counter() # when you really woke up
            lateness = actual - tick_time # jitter (how far behind schedule you were).

            # Data collection
            current_time = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds') # actuall data needed
            time_elapsed = (time.perf_counter() - start)
            t_ms +=  int(round(time_elapsed * 1000) )# elapsed time
            if logger.source == "sim":
                temperature_simulated = logger.baseline + 2* math.sin(2*math.pi * time_elapsed/60) + logger.drift * time_elapsed + random.gauss(0, logger.noise) # "sample"
            
            
            append_csv_row(af, current_time, t_ms, temperature_simulated)  # writing to csv file back

            
            if int(time_elapsed) > last_sec: # maeks sure its prints cycle 
                    print(f"\r[logger] t={t_ms}s  temp={temperature_simulated:5.2f} °C" + space,end='')
                    last_sec = time_elapsed # updating status gate
            samples +=1
            next_tick += interval # next start time + time interval
            
            if time_elapsed >= durations: #  stop when total elapsed reaches duration
                break
            if next_tick < time.perf_counter(): #If you’re really behind (missed multiple ticks)
                #  skip to next interval     
                next_tick += interval
except FileNotFoundError:
    print(f"\n\"{af}\" Yeah no file to sample")
print("...")

print(f"\r[logger] Done. Samples written: ~{samples}" + space)

   