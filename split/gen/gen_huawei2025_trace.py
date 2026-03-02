import os
import pandas as pd
from multiprocessing import Pool
from LambdaData import *
import pickle
from math import ceil
import statistics
import csv

save_dir = '/home/ugrads/j/jacob.criscione/faascachemod/GenData/traceGen/'
store = '/home/ugrads/j/jacob.criscione/faascachemod/GenData/trace_pckl/'
buckets = [str(i) for i in range(1, 121)]

datapath = '/home/ugrads/j/jacob.criscione/faascachemod/2019DataSet/'
datafile = "part-00001-a9db421e-592a-4ae3-9d62-fcd995ebd78b-c000.csv"

with open(os.path.join(datapath, datafile), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list = list(tb)
lambdas = {}
for i in range(1, len(row_list)-1):
    tWorker, funcName, workerCost, frontCost, mem  = float(row_list[i][0]),str(row_list[i][4]),float(row_list[i][7]),float(row_list[i][10]),float(row_list[i][16])
    trun = frontCost
    twarm = frontCost - workerCost
    if funcName not in lambdas:
        lambdas[funcName] = [[], [], []]
    lambdas[funcName][0].append(mem)
    lambdas[funcName][1].append(trun)
    lambdas[funcName][2].append(twarm)
for i in lambdas.keys():
    memAvg = statistics.fmean(lambdas[i][0])
    trunAvg = statistics.fmean(lambdas[i][1])
    twarmAvg = statistics.fmean(lambdas[i][2])
    lambdas[i] = (i, int(memAvg), trunAvg, twarmAvg, 1)
    
trace = []
for i in range(1, len(row_list)-1):
    tWorker, funcName  = float(row_list[i][0]),str(row_list[i][4])
    #print(lambdas[funcName][0])
    trace.append((LambdaData(funcName, lambdas[funcName][1], lambdas[funcName][2], lambdas[funcName][3]), tWorker))
    
with open(os.path.join(save_dir, "huawei.pckl"), "w+b") as f:
    # format: (lambdas, trace) => 
    # lambdas:    dict[func_name] = (mem_size, cold_time, warm_time, drop_time(obselete))
    # trace = [LambdaData(func_name, mem, cold_time, warm_time), start_time]
    data = (lambdas, trace)
    pickle.dump(data, f)