#!/usr/bin/python3
from collections import defaultdict
import numpy as np
import multiprocessing as mp
import pickle
from collections import defaultdict
import os
from pprint import pprint

import matplotlib as mpl
mpl.rcParams.update({'font.size': 14})
mpl.use('Agg')
import matplotlib.pyplot as plt
import argparse


def plot_results(result_dict, save_path):
    fig, ax = plt.subplots()
    plt.tight_layout()
    fig.set_size_inches(5,3)
    pols = ["LRU", "GD", "FREQ"]
    colors = ["black", "tab:green", "tab:red", "tab:orange", "tab:purple", "tab:brown", "c"]
    markers = ["o", "^", "1", "p", "*", "+", "x", "D", "h"]
    style = ["-", "--", ":"]
    pprint(result_dict)
    '''
    fname = dataname + "ColdStarts.pckl"
    rawdata_pth = os.path.join('/home/ugrads/j/jacob.criscione/faascachemod/GenData/figs/newplots', 'graph-data' + fname)
    with open(rawdata_pth, 'wb') as f:
        pickle.dump(result_dict, f)
    '''
    for i, policy in enumerate(pols):
        pts = sorted(result_dict[policy], key=lambda x: x[0])
        xs = [x/1024 for x,y in pts]
        ys = [y*100 for x,y in pts]
        print(policy, colors[i])
        ax.plot(xs, ys, label=policy, linestyle=style[i%3], color=colors[i]) #, marker=markers[i]

    ax.set_ylabel("% Cold Starts")
    ax.set_xlabel("Memory (GB)")
    ax.legend(bbox_to_anchor=(1,.6), loc="right", columnspacing=1)
    print(save_path)
    plt.savefig(save_path, bbox_inches="tight")
    #plt.savefig("myplot_cold.pdf")
    plt.close(fig)

def plot_QoSresults(result_dict, save_path):
    fig, ax = plt.subplots()
    plt.tight_layout()
    fig.set_size_inches(5,3)
    pols = ["LRU", "GD", "FREQ"]
    colors = ["black", "tab:green", "tab:red", "tab:orange", "tab:purple", "tab:brown", "c"]
    markers = ["o", "^", "1", "p", "*", "+", "x", "D", "h"]
    style = ["-", "--", ":"]
    pprint(result_dict)
    '''
    fname = dataname + "ColdStartsQoSsmall.pckl"
    rawdata_pth = os.path.join('/home/ugrads/j/jacob.criscione/faascachemod/GenData/figs/newplots', 'graph-data' + fname)
    with open(rawdata_pth, 'wb') as f:
        pickle.dump(result_dict, f)
    '''   
    for i, policy in enumerate(pols):
        pts = sorted(result_dict[policy], key=lambda x: x[0])
        xs = [x/1024 for x,y in pts]
        ys = [y*100 for x,y in pts]
        print(policy, colors[i])
        ax.plot(xs, ys, label=policy, linestyle=style[i%3], color=colors[i]) #, marker=markers[i]

    ax.set_ylabel("% Cold Starts")
    ax.set_xlabel("Memory (GB)")
    ax.legend(bbox_to_anchor=(1,.6), loc="right", columnspacing=1)
    print(save_path)
    plt.savefig(save_path, bbox_inches="tight")
    #plt.savefig("myplot_cold.pdf")
    plt.close(fig)

def plot_QoSLARGEresults(result_dict, save_path):
    fig, ax = plt.subplots()
    plt.tight_layout()
    fig.set_size_inches(5,3)
    pols = ["LRU", "GD", "FREQ"]
    colors = ["black", "tab:green", "tab:red", "tab:orange", "tab:purple", "tab:brown", "c"]
    markers = ["o", "^", "1", "p", "*", "+", "x", "D", "h"]
    style = ["-", "--", ":"]
    pprint(result_dict)
    
    fname = dataname + "ColdStartsQoSlarge.pckl"
    rawdata_pth = os.path.join('/home/ugrads/j/jacob.criscione/faascachemod/GenData/figs/newplots', 'graph-data' + fname)
    with open(rawdata_pth, 'wb') as f:
        pickle.dump(result_dict, f)
    
    for i, policy in enumerate(pols):
        pts = sorted(result_dict[policy], key=lambda x: x[0])
        xs = [x/1024 for x,y in pts]
        ys = [y*100 for x,y in pts]
        print(policy, colors[i])
        ax.plot(xs, ys, label=policy, linestyle=style[i%3], color=colors[i]) #, marker=markers[i]

    ax.set_ylabel("% Cold Starts")
    ax.set_xlabel("Memory (GB)")
    ax.legend(bbox_to_anchor=(1,.6), loc="right", columnspacing=1)
    print(save_path)
    plt.savefig(save_path, bbox_inches="tight")
    #plt.savefig("myplot_cold.pdf")
    plt.close(fig)

#data_path = r'/home/ubuntu/faascache-sim/output/analyzed'

def average_dicts(dlist):
    n = len(dlist)
    outdict = dict()
    #Assume that the keys are the same for all the dictionaries. 
    #Simple dicts only, not nested or anything
    keys = dlist[0].keys()
    for k in keys:
        vals = np.mean([adict[k] for adict in dlist])
        outdict[k] = vals 
        
    return outdict

def get_info_from_file(filename):
    if "LONG-TTL" in filename:
        num_funcs, mem, run = filename[:-5][9:].split("-")
        policy = "LONG-TTL"
    else:
        policy, num_funcs, mem, run = filename[:-5].split("-")
    return policy, int(num_funcs), int(mem), run

def load_data(path):
    with open(path, "r+b") as f:
        return pickle.load(f)

def plot_run(results_dict, num_funcs):
    results_per_policy = defaultdict(list) # p -> [global-dicts]

    for mem in results_dict.keys():
        accesses_per_policy = defaultdict(int) # p -> [global-dicts]
        misses_per_policy = defaultdict(int) # p -> [global-dicts]
        averaged_result_dict = dict()
        # if mem <= 50000:
        for policy in results_dict[mem].keys():
            analysis = results_dict[mem][policy]
            for func in analysis.keys():
                if func != "global":
                    print(analysis[func]["accesses"])
                    accesses_per_policy[policy] += analysis[func]["accesses"]
                    misses_per_policy[policy] += analysis[func]["misses"]

            results_per_policy[policy].append((mem , misses_per_policy[policy] / accesses_per_policy[policy]))

    pth = os.path.join(plot_dir, "cold_drop_mem-{}.pdf".format(num_funcs))
    #pth = os.path.join(plot_dir, "QoS_cold_drop_mem-{}.pdf".format(num_funcs))
    #pth = os.path.join(plot_dir, "QoSLARGE_cold_drop_mem-{}.pdf".format(num_funcs))
    plot_results(results_per_policy, pth)

def plot_QoSrun(results_dict, num_funcs):
    results_per_policy = defaultdict(list) # p -> [global-dicts]

    for mem in results_dict.keys():
        accesses_per_policy = defaultdict(int) # p -> [global-dicts]
        misses_per_policy = defaultdict(int) # p -> [global-dicts]
        averaged_result_dict = dict()
        # if mem <= 50000:
        for policy in results_dict[mem].keys():
            analysis = results_dict[mem][policy]
            for func in analysis.keys():
                if func != "global":
                    accesses_per_policy[policy] += analysis[func]["accesses"]
                    misses_per_policy[policy] += analysis[func]["misses"]

            results_per_policy[policy].append((mem , misses_per_policy[policy] / (accesses_per_policy[policy])))

    pth = os.path.join(plot_dir, "QoScold_drop_mem-{}.pdf".format(num_funcs))
    #pth = os.path.join(plot_dir, "QoS_cold_drop_mem-{}.pdf".format(num_funcs))
    #pth = os.path.join(plot_dir, "QoSLARGE_cold_drop_mem-{}.pdf".format(num_funcs))
    plot_QoSresults(results_per_policy, pth)

def plot_QoSlargerun(results_dict, num_funcs):
    results_per_policy = defaultdict(list) # p -> [global-dicts]

    for mem in results_dict.keys():
        accesses_per_policy = defaultdict(int) # p -> [global-dicts]
        misses_per_policy = defaultdict(int) # p -> [global-dicts]
        averaged_result_dict = dict()
        # if mem <= 50000:
        for policy in results_dict[mem].keys():
            analysis = results_dict[mem][policy]
            for func in analysis.keys():
                if func != "global":
                    accesses_per_policy[policy] += analysis[func]["accesses"]
                    misses_per_policy[policy] += analysis[func]["misses"]

            results_per_policy[policy].append((mem , misses_per_policy[policy] / (accesses_per_policy[policy])))

    pth = os.path.join(plot_dir, "QoSLARGEcold_drop_mem-{}.pdf".format(num_funcs))
    #pth = os.path.join(plot_dir, "QoS_cold_drop_mem-{}.pdf".format(num_funcs))
    #pth = os.path.join(plot_dir, "QoSLARGE_cold_drop_mem-{}.pdf".format(num_funcs))
    plot_QoSLARGEresults(results_per_policy, pth)

def plot_all(args):
    data = dict()
    funcs = args.num_funcs
    filt = "-{}-".format(funcs)
    for file in os.listdir(data_path):
        if filt in file and "b" in file and "LONG-TTL" not in file and file.endswith(".pckl") and "QoS" not in file and "QoSLARGE" not in file and "OVERALLQoS" not in file and "OVERALLQoSLARGE" not in file and "smallovertotal" not in file and "BIGovertotal" not in file:
        #if filt in file and "b" in file and "LONG-TTL" not in file and file.endswith(".pckl") and "QoS" in file:
        #if filt in file and "b" in file and "LONG-TTL" not in file and file.endswith(".pckl") and "QoSLARGE" in file:
            #print(file)
            policy, num_funcs, mem, run = get_info_from_file(file)
            if 1000 <= mem <= 80000:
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

    plot_run(data, funcs)

def plot_QoS(args):
    data = dict()
    funcs = args.num_funcs
    filt = "-{}-".format(funcs)
    for file in os.listdir(data_path):
        if filt in file and "b" in file and "LONG-TTL" not in file and file.endswith(".pckl") and "QoSLRU" in file:
        #if filt in file and "b" in file and "LONG-TTL" not in file and file.endswith(".pckl") and "QoSLARGE" in file:
            #print(file)
            policy, num_funcs, mem, run = get_info_from_file(file)
            if 1000 <= mem <= 80000:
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

    plot_QoSrun(data, funcs)

def plot_QoSlarge(args):
    data = dict()
    funcs = args.num_funcs
    filt = "-{}-".format(funcs)
    for file in os.listdir(data_path):
        if filt in file and "b" in file and "LONG-TTL" not in file and file.endswith(".pckl") and "QoSLARGELRU" in file:
            #print(file)
            policy, num_funcs, mem, run = get_info_from_file(file)
            if 1000 <= mem <= 80000:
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

    plot_QoSlargerun(data, funcs)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='plot FaasCache Simulation')
    parser.add_argument("--analyzed_dir", type=str, required=False)
    parser.add_argument("--plot_dir", type=str, required=False)
    parser.add_argument("--num_funcs", type=int, required=False)
    parser.add_argument("--version_dir", type=str, required=False)
    args = parser.parse_args()
    data_path = args.analyzed_dir
    plot_dir = args.plot_dir
    dataname = args.version_dir
    plot_all(args)
    plot_QoS(args)
    plot_QoSlarge(args)