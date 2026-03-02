#!/usr/bin/python3
from collections import defaultdict
import numpy as np
import multiprocessing as mp
import pickle
from collections import defaultdict
import os
from pprint import pprint
from math import floor
from datetime import datetime
import pandas as pd
import re
import csv

import matplotlib as mpl
mpl.rcParams.update({'font.size': 14})
mpl.use('Agg')
import matplotlib.pyplot as plt
import argparse

# data_path = "/data2/alfuerst/azure/functions/trace_runs_updated"
#memory_path = r'/home/ubuntu/faascache-sim/output/analyzed'
#log_dir = r'/home/ubuntu/faascache-sim/output/logs'

def get_info_from_file(filename):
    policy, num_funcs, mem, run, csvType = filename[:-4].split("-")
    return policy, int(float(num_funcs)), int(float(mem)), run, csvType

def get_general_info_from_file(filename):
    policy, num_funcs, mem, run, _ = filename[:-5].split("-")
    return policy, int(float(num_funcs)), int(float(mem)), run

def if_BIG_C_exist(path, filename):
    #keywords = ['BIG_C_']
    #policy, num_funcs, mem, run, _ = filename[:-5].split("-")
    #need BIG_C_ in filename to pass this check
    BIG_C_policy = "BIG_C_"+filename
    file_path = os.path.join(path, BIG_C_policy)
    if os.path.exists(file_path):
        policy, num_funcs, mem, run, _ = BIG_C_policy[:-5].split("-")
        return policy, int(float(num_funcs)), int(float(mem)), run

def load_data(path):
    with open(path, "r+b") as f:
        return pickle.load(f)
        
def handle_bad_line(line):
    # Convert list to string if necessary
    if isinstance(line, list):
        line = ','.join(str(val) for val in line)
    
    # Split the line by commas
    line_values = line.split(',')
    
    # Extract the last value that is contained within brackets
    last_value = ','.join(re.findall('\[.*?\]', line)[-1:])
    
    # Create a list of values with the last value joined
    values = line_values[:-1] + [last_value]
    
    # Return the list of values
    return values

def compute_QoSLARGEmem_per_min(file, ret=False):
    pth = os.path.join(log_dir, file)
    policy, num_funcs, mem_cap, run = get_general_info_from_file(file)
    fname = "QoSLARGE{}-{}-{}-{}-".format(policy, num_funcs, mem_cap, run)
    memUsageFname = os.path.join(log_dir, file)

    try:
        df = pd.read_csv(memUsageFname, on_bad_lines='skip', low_memory=False)
    except:
        print(file)
        raise
    start = {"time":0, "reason":"fix","mem_used":df.at[0, "mem_used"], "mem_size":0, "extra":"N/A"}
    end = {"time": 24 * 59 * 60 * 1000, "reason": "fix", "mem_used": df.at[len(df)-1, "mem_used"], "mem_size": 0, "extra": "N/A"}
    # print(start)
    # print(end)
    df2 = pd.DataFrame([start, end], columns=df.columns)
    df = pd.concat([df, df2])

    sort = df.sort_values(by=["time", "mem_used"])
    dedup = sort.drop_duplicates(subset=["time"], keep="last")
    dedup.index = (dedup["time"] / 1000).apply(datetime.fromtimestamp)
    # upsample to second detail since there may be gaps
    # then downsample to minute buckets for 
    dedup = dedup.resample("S").mean(numeric_only=True).interpolate().resample("1Min").interpolate()

    save_path = "QoSLARGE{}-{}-{}-{}.npy".format(policy, num_funcs, mem_cap, run)
    save_path = os.path.join(memory_path, save_path)
    d = dedup["mem_used"].to_numpy(copy=True)
    if len(d) != 1440:
        d.resize(1440)
    # saved as numpy array in one minute buckets of average memory usage across the minute
    np.save(save_path, d)

def compute_mem_per_min(file, ret=False):
    pth = os.path.join(log_dir, file)
    policy, num_funcs, little_mem, run, csvType = get_info_from_file(file)
    #fname = "{}-{}-{}-{}-".format(policy, num_funcs, mem_cap, run)
    #BIG_C_policy, num_funcs, little_mem, run = if_BIG_C_exist(log_dir, file)
    memUsageFname = os.path.join(log_dir, file)
    #print(memUsageFname)
    print("this is the accessed path: \n")
    print(memUsageFname)
    #bigC opening additional                                    #MANSET
    #bigCfname = "{}-{}-{}-{}-".format("BIG_C"+policy, num_funcs, mem_cap/3, run)
    #bigCmemUsageFname = os.path.join(log_dir, file)
    #print(bigCmemUsageFname)
    try:
        df = pd.read_csv(memUsageFname, on_bad_lines='skip', low_memory=False) #engine='python', on_bad_lines=handle_bad_line
        #df = pd.read_csv(memUsageFname, error_bad_lines=False, warn_bad_lines=False, low_memory=False)
        #df = pd.read_csv(memUsageFname, warn_bad_lines=False, low_memory=False)
        #dfBIG = pd.read_csv(bigCmemUsageFname, on_bad_lines='skip', low_memory=False) #on_bad_lines='skip', warn_bad_lines=False
        #dfBIG = pd.read_csv(bigCmemUsageFname, on_bad_lines=handle_bad_line)
        #print("\n\n-------------")
        #print(memUsageFname)
    except:
        print('\nsmall C ERROR ON THIS FILE:' + file + '\n\n')
        raise
    #will reach
    start = {"time":0, "reason":"fix","mem_used":df.at[0, "mem_used"], "mem_size":0, "extra":"N/A"}
    #will not reach
    end = {"time": 24 * 59 * 60 * 1000, "reason": "fix", "mem_used": df.at[len(df)-1, "mem_used"], "mem_size": 0, "extra": "N/A"} 
    # print(start)
    # print(end)
    #start = dict.values(start)
    #end = dict.values(end)
    df2 = pd.DataFrame([start, end], columns=df.columns)
    #df2.to_csv('test_df2', sep=',', index=False, encoding='utf-8')
    #df = df.concat(df2)
    #df = df2[start, end].str.cat(sep=', ')
    df = pd.concat([df, df2])
    
    global bigCmemUsageFname
    
    keyword1 = {'BIG_C_'}
    keyword2 = str(little_mem*(1/4))
    print(keyword2)
    print(csvType)
    bigCfile = "{}-{}-{}-{}-{}.csv".format("BIG_C_"+policy, num_funcs, keyword2, run, csvType)
    bigCmemUsageFname = os.path.join(log_dir, bigCfile)
    #BIG_C_policy = "BIG_C_"+file
    '''
    filename = os.fsdecode(BIG_C_policy)
    print(filename)

    if filename.startswith("BIG_C_"):
        for keyword2 in keyword2:
            if keyword2 in filename:
                #BIG_C_policy, num_funcs, mem_cap, run = if_BIG_C_exist(log_dir, file)
                bigCmemUsageFname = "{}-{}-{}-{}-{}".format("BIG_C"+policy, num_funcs, keyword2, run, csvType)
                #bigCmemUsageFname = os.path.join(log_dir, "BIG_C_"+file)
                return bigCmemUsageFname
            else:
                print("THIS CODE DIDN'T WORK DUDE\n")
    '''
    #bigCmemUsageFname = get_BIG_C_name(file)
    try:
        dfBIG = pd.read_csv(bigCmemUsageFname, on_bad_lines='skip', low_memory=False) #on_bad_lines='skip', warn_bad_lines=False
        #dfBIG = pd.read_csv(bigCmemUsageFname, error_bad_lines=False, warn_bad_lines=False, low_memory=False)
    except:
        print('\nBIG C ERROR ON THIS FILE:' + file + '\n\n')
        raise
    print(dfBIG)

    startBIGC = {"time":0, "reason":"fix","mem_used":dfBIG.at[0, "mem_used"], "mem_size":0, "extra":"N/A"}
    endBIGC = {"time": 24 * 59 * 60 * 1000, "reason": "fix", "mem_used": dfBIG.at[len(dfBIG)-1, "mem_used"], "mem_size": 0, "extra": "N/A"}
    df2BIGC = pd.DataFrame([startBIGC, endBIGC], columns=dfBIG.columns)
    #dfBIG = dfBIG.concat(df2BIGC)
    #dfBIG = df2BIGC['columns'].str.cat(sep=', ')
    dfBIG = pd.concat([dfBIG, df2BIGC])

    combined_compute_mem_per_min(df, dfBIG, file)

def combined_compute_mem_per_min(little_C, BIG_C, file):
    reverse_mem_value = args.reverse_mem_value
        #Combine the two data sets
    finalDF = pd.concat([little_C, BIG_C])
    #smallCdf = pd[little_C]
    #bigCdf = pd[BIG_C]
    #finalDF.to_csv('test_finalDF', sep=',', index=False, encoding='utf-8')

    sort = finalDF.sort_values(by=["time", "mem_used"])
    dedup = sort.drop_duplicates(subset=["time"], keep="last")
    dedup.index = (dedup["time"] / 1000).apply(datetime.fromtimestamp)
    # upsample to second detail since there may be gaps
    # then downsample to minute buckets for 
    #dedup.to_csv('test_dedup', sep=',', index=False, encoding='utf-8')
    #dedup = dedup[~dedup.index.duplicated()]
    dedup = dedup.resample("S").mean(numeric_only=True).interpolate().resample("1Min").interpolate()
    policy, num_funcs, mem_cap, run = get_general_info_from_file(file)
    save_path = "{}-{}-{}-{}.npy".format(policy, num_funcs, int(float(mem_cap*(5/4))), run)
    #print("\n\n--"+save_path+"--\n\n")
    save_path = os.path.join(memory_path, save_path)
    #save_path = memory_path + save_path
    d = dedup["mem_used"].to_numpy(copy=True)
    if len(d) != 1440:
        d.resize(1440)
    # saved as numpy array in one minute buckets of average memory usage across the minute
    #print("\n\n--"+save_path+"--\n\n")
    np.save(save_path, d)

def compute_all():
    with mp.Pool() as pool:                                                                                                      #Only Call on small C
        files = [file for file in os.listdir(log_dir) if os.path.isfile(os.path.join(log_dir, file)) and "memusagehist" in file and not "BIG_C" in file]
        #files = [file for file in os.listdir(log_dir) if os.path.isfile(os.path.join(log_dir, file)) and "memusagehist" in file]
        print("computing {} files".format(len(files)))
        pool.map(compute_mem_per_min, files)

def compute_QoSLARGE():
    with mp.Pool() as pool:
        files = [file for file in os.listdir(log_dir) if os.path.isfile(os.path.join(log_dir, file)) and "memusagehist" in file and "BIG_C" in file]
        #files = [file for file in os.listdir(log_dir) if os.path.isfile(os.path.join(log_dir, file)) and "memusagehist" in file]
        print("computing {} files".format(len(files)))
        pool.map(compute_QoSLARGEmem_per_min, files)


def compute_one():
    data = np.zeros(60*24)
    events = 0
    cnt = 0
    for file in os.listdir(log_dir):
        if "TTL-1000-4096-" in file:
            cnt += 1
            pth = os.path.join(log_dir, file)
            data += compute_mem_per_min(pth, ret=True)

    data = data / cnt
    print(cnt)
    print(data) 
    print(data.mean())

if __name__ == "__main__":
    # pth = "TTL-392-16000-b-memusagehist.csv"
    # compute_mem_per_min(pth)
    # compute average memory usage per-minute of each run

    parser = argparse.ArgumentParser(description='analyze FaasCache Simulation')
    parser.add_argument("--analyzed_dir", type=str, required=False)#not used
    parser.add_argument("--log_dir", type=str, required=False)
    parser.add_argument("--reverse_mem_value", type=float, required=False)
    args = parser.parse_args()
    log_dir= args.log_dir
    memory_path = args.analyzed_dir
    compute_all()
    compute_QoSLARGE()