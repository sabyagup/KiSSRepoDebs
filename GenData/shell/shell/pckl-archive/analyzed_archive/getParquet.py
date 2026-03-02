from collections import defaultdict
import numpy as np
import multiprocessing as mp
import pickle
from collections import defaultdict
import os
from pprint import pprint
import matplotlib.ticker as ticker
import math
import pandas as pd
import argparse

def dump_csv(dictlist, name):
    fields = ["Cold Start %", "Drop %"]
    for i in range(len(dictlist)):
        with open(name[i]+".csv",'w') as csvfile:
            csvfile.write('Resource Pool Size (MB),'+fields[i]+"\n")
            for j in (dictlist[i]):
                print(j)
                csvfile.write(str(j[0])+','+str(j[1]*100)+"\n")
        df = pd.read_csv(name[i]+".csv")
        parquet_file = "./plots/Data/" + name[i]+".parquet"
        df.to_parquet(parquet_file, engine='fastparquet', index=False)
                        
        
def get_info_from_file(filename):
    if "LONG-TTL" in filename:
        num_funcs, mem = filename[:-5][9:].split("-")
        policy = "LONG-TTL"
    else:
        policy, num_funcs, mem = filename[:-5].split("-")
    policy.replace('QoS', '')
    policy.replace('LARGE', '')
    return policy, num_funcs, int(mem)

def load_data(path):
    with open(path, "r+b") as f:
        return pickle.load(f)
        
def plot_run(results_dict):
    coldPer_tot_acc = defaultdict(list) # p -> [global-dicts]
    coldPer_srv_acc = defaultdict(list)
    eat_sum = defaultdict(list)
    eat_with_drop = defaultdict(list)
    dropPer = defaultdict(list)
    #dropLat = defaultdict(list)
    prcntInc = defaultdict(list)

    for mem in results_dict.keys():
        accesses_per_policy = defaultdict(int) # p -> [global-dicts]
        misses_per_policy = defaultdict(int) # p -> [global-dicts]
        drops_per_policy = defaultdict(int)
        eat_per_policy = defaultdict(int)
        eat_with_drop_per_policy = defaultdict(int)
        #drop_latency = defaultdict(int)
        averaged_result_dict = dict()
        prcntIncPer = defaultdict(int)
        
        
        # if mem <= 50000:
        for policy in results_dict[mem].keys():
            analysis = results_dict[mem][policy]
            for func in analysis.keys():
                if func != "global":
                    #print(analysis[func]["accesses"])
                    accesses_per_policy[policy] += analysis[func]["accesses"]
                    misses_per_policy[policy] += analysis[func]["misses"]
                    drops_per_policy[policy] += analysis[func]["dropped"]
                    eat_per_policy[policy] += analysis[func]["eat"]
                    eat_with_drop_per_policy[policy] += analysis[func]["eat_with_drop"]
                    #drop_latency[policy] += analysis[func]["dropped_latency"]
            coldPer_tot_acc[policy].append((mem , misses_per_policy[policy] / (accesses_per_policy[policy] + drops_per_policy[policy])))
            coldPer_srv_acc[policy].append((mem , misses_per_policy[policy] / (accesses_per_policy[policy]+0.00000000001)))
            eat_sum[policy].append((mem , eat_per_policy[policy]))
            eat_with_drop[policy].append((mem , eat_with_drop_per_policy[policy]))
            dropPer[policy].append((mem , drops_per_policy[policy] / (accesses_per_policy[policy] + drops_per_policy[policy])))
            #dropLat[policy].append((mem , drop_latency[policy]))
            #dropLat[policy].append((mem , analysis["global"]["wted_increase"]))

    #pth = os.path.join(plot_dir, "cold_drop_mem-{}.pdf".format(num_funcs))
    #pth = os.path.join(plot_dir, "QoS_cold_drop_mem-{}.pdf".format(num_funcs))
    #pth = os.path.join(plot_dir, "QoSLARGE_cold_drop_mem-{}.pdf".format(num_funcs))
    return coldPer_srv_acc, coldPer_tot_acc, eat_sum, dropPer, eat_with_drop#, dropLat
    
def plot_all(data_path):
    data = dict()
    for file in os.listdir(data_path):
        if  "LONG-TTL" not in file and file.endswith(".pckl") and "QoS" not in file and "QoSLARGE" not in file and "OVERALLQoS" not in file and "OVERALLQoSLARGE" not in file and "smallovertotal" not in file and "BIGovertotal" not in file:
        #if filt in file and "b" in file and "LONG-TTL" not in file and file.endswith(".pckl") and "QoS" in file:
        #if filt in file and "b" in file and "LONG-TTL" not in file and file.endswith(".pckl") and "QoSLARGE" in file:
            #print(file)
            policy, num_funcs, mem = get_info_from_file(file)
            if 2000 <= mem <= 24000:
                # policy: string
                # analysis: output from analyze_timings
                # capacity_misses: dict[func_name] = invocations_not_handled
                # len_trace: long
                # print(file)
                tup = load_data(os.path.join(data_path, file))
                #print(tup)
                #print(len(tup))
                if len(tup) == 3:
                    policy, analysis, capacity_misses = tup
                else:
                    policy, analysis, capacity_misses, len_trace = tup
                if mem not in data:
                    data[mem] = dict()

                data[mem][policy] = analysis

    return plot_run(data)

def plot_QoS(data_path):
    data = dict()
    for file in os.listdir(data_path):
        if "LONG-TTL" not in file and file.endswith(".pckl") and "QoS" in file and "QoSLARGE" not in file:
            policy, num_funcs, mem = get_info_from_file(file)
            if 2000 <= mem <= 24000:
                # policy: string
                # analysis: output from analyze_timings
                # capacity_misses: dict[func_name] = invocations_not_handled
                # len_trace: long
                # print(file)
                tup = load_data(os.path.join(data_path, file))
                #print(tup)
                #print(len(tup))
                if len(tup) == 3:
                    policy, analysis, capacity_misses = tup
                else:
                    policy, analysis, capacity_misses, len_trace = tup
                if mem not in data:
                    data[mem] = dict()

                data[mem][policy] = analysis
    return plot_run(data)
    
def plot_QoSlarge(data_path):
    data = dict()
    for file in os.listdir(data_path):
        if  "LONG-TTL" not in file and file.endswith(".pckl") and "QoSLARGE" in file:
            #print(file)
            policy, num_funcs, mem = get_info_from_file(file)
            if 2000 <= mem <= 24000:
                # policy: string
                # analysis: output from analyze_timings
                # capacity_misses: dict[func_name] = invocations_not_handled
                # len_trace: long
                # print(file)
                tup = load_data(os.path.join(data_path, file))
                #print(tup)
                #print(len(tup))
                if len(tup) == 3:
                    policy, analysis, capacity_misses = tup
                else:
                    policy, analysis, capacity_misses, len_trace = tup
                if mem not in data:
                    data[mem] = dict()

                data[mem][policy] = analysis
    return plot_run(data)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Run FaasCache Simulation')
    parser.add_argument("--name", type=str, required=False)
    parser.add_argument("--dir_name", type=str, required=False)
    args = parser.parse_args()
    dataPath = args.dir_name[:-1]
    print(dataPath)
    names = [args.name+"-cold-starts", args.name + "-drops"]
    namesQoS = [args.name+"-cold-starts-QoS", args.name + "-drops-QoS"]
    namesQoSlarge = [args.name+"-cold-starts-QoSlarge", args.name + "-drops-QoSlarge"]
    All = plot_all(dataPath)
    QoS = plot_QoS(dataPath)
    QoSlarge = plot_QoSlarge(dataPath)
    for i in (All[0]['LRU']):
        print(i)
    dump_csv([All[0]['LRU'], All[3]['LRU']], names)
    dump_csv([QoS[0]['LRU'], QoS[3]['LRU']], namesQoS)
    dump_csv([QoSlarge[0]['LRU'], QoSlarge[3]['LRU']], namesQoSlarge)