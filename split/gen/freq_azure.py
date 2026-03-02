import os
import pandas as pd
from multiprocessing import Pool
from LambdaData import *
import pickle
from math import ceil
import numpy as np

store = '/home/ugrads/j/jacob.criscione/faascachemod/GenData/trace_pckl/'
buckets = [str(i) for i in range(1, 1441)]

datapath = '/home/ugrads/j/jacob.criscione/faascachemod/2019DataSet/'
durations = "function_durations_percentiles.anon.d11.csv"
invocations = "invocations_per_function_md.anon.d11.csv"
mem_fnames = "app_memory_percentiles.anon.d11.csv"

invocationList = {}
mems = []

def trace_row(data):
    print("STARTING TRACE_ROW")
    index, row = data
    secs_p_min = 60
    milis_p_sec = 1000
    trace = list()
    lambdas = dict()
    cold_dur = int(row["Maximum"])
    warm_dur = int(row["Average"])
    drop_dur = int(row["Minimum"])
    mem = int(row["divvied"])
    k = index
    d = LambdaData(k, mem, cold_dur, warm_dur, drop_dur)
    lambdas[k] = (k, mem, cold_dur, warm_dur, drop_dur)
    
    global invocationList, mems
    functionInvocs = 0
    minutes = 0
    mems.append(mem)
        
    for minute, invocs in enumerate(row[buckets]):
        if minute not in invocationList:
            invocationList[minute] = [0,0,0.000000001,0.000000001]
        start = minute * secs_p_min * milis_p_sec
        if mem <= 100: #90th Percentile
          invocationList[minute][0] += invocs
          invocationList[minute][2] += 1
        if mem > 100:
          invocationList[minute][1] += invocs
          invocationList[minute][3] += 1
        if invocs == 0:
            continue
        elif invocs == 1:
            trace.append((d, start))
            minutes += 1
        else:
            every = (secs_p_min*milis_p_sec) / invocs
            trace += [(d, start + i*every) for i in range(round(invocs))]
            minutes += 1
    out_trace = sorted(trace, key=lambda x:x[1]) #(lamdata, t)
'''
    out_pth = os.path.join(store, index+".pckl")
    # files are traces themselves. Just need to combine them together
    # format: (lambdas, trace) => 
    # lambdas:    dict[func_name] = (mem_size, cold_time, warm_time)
    # trace = [LambdaData(func_name, mem, cold_time, warm_time), start_time]
    with open(out_pth, "w+b") as f:
        pickle.dump((lambdas, out_trace), f)
    # return lambdas, out_trace
'''
def divive_by_func_num(row):
    print("divive by func num")
    return ceil(row["AverageAllocatedMb"] / group_by_app[row["HashApp"]])

file = os.path.join(datapath, durations.format(1))
print("opening this datapath: ")
print(datapath)
print(file)
durations = pd.read_csv(file)
durations.index = durations["HashFunction"]
durations = durations.drop_duplicates("HashFunction")

group_by_app = durations.groupby("HashApp").size()

file = os.path.join(datapath, invocations.format(1))
invocations = pd.read_csv(file)
invocations = invocations.dropna()
invocations.index = invocations["HashFunction"]
print(invocations)
sums = invocations.sum(axis=1, numeric_only=True)
invocations = invocations[sums > 1] # action must be invoked at least twice
invocations = invocations.drop_duplicates("HashFunction")

joined = invocations.join(durations, how="inner", lsuffix='', rsuffix='_durs')

file = os.path.join(datapath, mem_fnames.format(1))
memory = pd.read_csv(file)
memory = memory.drop_duplicates("HashApp")
memory.index = memory["HashApp"]

new_mem = memory.apply(divive_by_func_num, axis=1, raw=False, result_type='expand')
memory["divvied"] = new_mem

joined = joined.join(memory, how="inner", on="HashApp", lsuffix='', rsuffix='_mems')
print(len(durations))
print(len(memory))
print(len(invocations))
print(len(joined))
'''
with Pool() as p:
    p.map(trace_row, joined.iterrows())
'''

for i in joined.iterrows():
    trace_row(i) 
print(np.percentile(mems, 80))
with open("AzureFreq.csv",'w') as csvfile:
    csvfile.write('Minute,Avg Small Invocations per Minute,Avg Large Invocations per Minute'+"\n")
    for i in invocationList.keys():
        csvfile.write(str(i)+","+str(invocationList[i][0])+","+str(invocationList[i][1])+"\n")