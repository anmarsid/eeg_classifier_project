import numpy as np
import mne
import matplotlib.pyplot as plt
import pandas as pd
import scipy

#Calculating descriptive statistics for the EEG data
def desc_stats(data_uv):
    mean_data = data_uv.mean(axis = 1)
    stdev_data = data_uv.std(axis = 1)
    min_data = data_uv.min(axis = 1)
    max_data = data_uv.max(axis = 1)
    signal_range_data = np.ptp(data_uv, axis = 1)
    return mean_data, stdev_data, min_data, max_data, signal_range_data

# Displaying descriptive statistics for the EEG data
def table_stats(data_uv, ch_names):
    mean_data, stdev_data, min_data, max_data, signal_range_data = desc_stats_eeg(data_uv)
    display_stats = pd.DataFrame({
        "Mean": mean_data,
        "Standard Deviation": stdev_data,
        "Minimum": min_data,
        "Maximum": max_data,
        "Signal Range": signal_range_data
    })  
    display_stats.index = selected_s001_r12.ch_names
    return display_stats

def slice_data(data_uv, tmin, tmax, sfreq):
    start_idx = int(tmin * sfreq)
    end_idx = int(tmax * sfreq)
    return data_uv[:, start_idx:end_idx]
