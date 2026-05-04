import numpy as np 
import matplotlib.pyplot as plt
import os
import shutil
from scipy.signal import savgol_filter


#Comment out after installing
!pip install tqdm
from tqdm import tqdm


#For Windows: 
#ROOT = %USERPROFILE%\Documents\folder
#For mac/Linux
ROOT = os.path.expanduser("~/Desktop/For_Arlo")

runs = ["run1", "run2", "run4"]     #Add all the runs you want to merge to this list 

absorb_data = []

for run in runs:
    folder = os.path.join(ROOT, run, "Absorb")
    files = sorted(os.listdir(folder))      #Sorts all the data files in each folder alphabetically and puts them in a list 
    run_absorb_data = []
    for f in files:
        file_absorb_data = np.loadtxt(os.path.join(folder, f), delimiter='\t')
        if file_absorb_data.shape[0] < 200:
            file_absorb_data = np.pad(file_absorb_data, ((0, 200 - file_absorb_data.shape[0]), (0, 0)))
        run_absorb_data.append(file_absorb_data)
    absorb_data.append(run_absorb_data) 

absorb_data = np.array(absorb_data)       #Now, we have a list of all the data, data[n runs][38 time delays][200 passes][2048 pixels ]



pump_data = []

for run in runs:
    folder = os.path.join(ROOT, run, "Pump")
    files = sorted(os.listdir(folder))      #Sorts all the data files in each folder alphabetically and puts them in a list 
    run_pump_data = []
    for f in files:
        file_pump_data = np.loadtxt(os.path.join(folder, f), delimiter='\t')
        if file_pump_data.shape[0] < 200:
            file_pump_data = np.pad(file_pump_data, ((0, 200 - file_pump_data.shape[0]), (0, 0)))
        run_pump_data.append(file_pump_data)
    pump_data.append(run_pump_data) 

pump_data = np.array(pump_data)       #Now, we have a list of all the data, data[n runs][38 time delays][200 passes][2048 pixels ]



probe_data = []

for run in runs:
    folder = os.path.join(ROOT, run, "Probe")
    files = sorted(os.listdir(folder))      #Sorts all the data files in each folder alphabetically and puts them in a list 
    run_probe_data = []
    for f in files:
        file_probe_data = np.loadtxt(os.path.join(folder, f), delimiter='\t')
        if file_probe_data.shape[0] < 200:
            file_probe_data = np.pad(file_probe_data, ((0, 200 - file_probe_data.shape[0]), (0, 0)))
        run_probe_data.append(file_probe_data)
    probe_data.append(run_probe_data) 

probe_data = np.array(probe_data)       #Now, we have a list of all the data, data[n runs][38 time delays][200 passes][2048 pixels ]

print('absorb data is a 3-D array with shape', absorb_data)
print('absorb data is a 3-D array with shape', pump_data)
print('absorb data is a 3-D array with shape', probe_data)

merged_absorb = np.concatenate(absorb_data, axis=1)
merged_pump   = np.concatenate(pump_data, axis=1)
merged_probe  = np.concatenate(probe_data, axis=1)


print('absorb data is a 3-D array with shape', merged_absorb.shape)
print('pump data is a 3-D array with shape', merged_pump.shape)
print('probe data is a 3-D array with shape', merged_probe.shape)


MERGED_DIR = os.path.expanduser("~/Desktop/merged_data") #Change merged_data to whatever you want the folder to be called 
os.makedirs(os.path.join(MERGED_DIR, "Pump"), exist_ok=True)
os.makedirs(os.path.join(MERGED_DIR, "Probe"), exist_ok=True)
os.makedirs(os.path.join(MERGED_DIR, "Absorb"), exist_ok=True)

os.makedirs(os.path.join(MERGED_DIR, "Avg Pump"), exist_ok=True)
os.makedirs(os.path.join(MERGED_DIR, "Avg Probe"), exist_ok=True)
os.makedirs(os.path.join(MERGED_DIR, "Avg Absorb"), exist_ok=True)


#This saves the the merged files to the desktop so they can be pulled from for processing
for i, filename in tqdm(enumerate(sorted(os.listdir(os.path.join(ROOT, "run1", "Absorb"))))):
    np.savetxt(os.path.join(MERGED_DIR, "Absorb", filename), merged_absorb[i], delimiter='\t')

for i, filename in tqdm(enumerate(sorted(os.listdir(os.path.join(ROOT, "run1", "Pump"))))):
    np.savetxt(os.path.join(MERGED_DIR, "Pump", filename), merged_pump[i], delimiter='\t')

for i, filename in tqdm(enumerate(sorted(os.listdir(os.path.join(ROOT, "run1", "Probe"))))):
    np.savetxt(os.path.join(MERGED_DIR, "Probe", filename), merged_probe[i], delimiter='\t')

#Take average of all 600 passes 

averaged_absorb = np.mean(merged_absorb, axis=1)
averaged_pump = np.mean(merged_pump, axis=1)
averaged_probe = np.mean(merged_probe, axis=1)

for i, filename in tqdm(enumerate(sorted(os.listdir(os.path.join(ROOT, "run1", "Absorb"))))):
    np.savetxt(os.path.join(MERGED_DIR, "Avg Absorb", filename), averaged_absorb[i], delimiter='\t')

for i, filename in tqdm(enumerate(sorted(os.listdir(os.path.join(ROOT, "run1", "Pump"))))):
    np.savetxt(os.path.join(MERGED_DIR, "Avg Pump", filename), averaged_pump[i], delimiter='\t')

for i, filename in tqdm(enumerate(sorted(os.listdir(os.path.join(ROOT, "run1", "Probe"))))):
    np.savetxt(os.path.join(MERGED_DIR, "Avg Probe", filename), averaged_probe[i], delimiter='\t')




