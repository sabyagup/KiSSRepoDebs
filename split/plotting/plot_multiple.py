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

import matplotlib as mpl
mpl.rcParams.update({'font.size': 14})
mpl.use('Agg')
import matplotlib.pyplot as plt
import argparse


def dump_csv(dictlist, name):
    for i in range(len(dictlist)):
        df = pd.DataFrame(dictlist[i])
        df.to_csv(name[i])

def plot_eat(dictList, save_path, labelList, pols, xlabel, ylabel, title, plotname):
    fig, ax = plt.subplots()
    plt.tight_layout()
    fig.set_size_inches(8,12)
    plt.grid()
    #pols = ["LRU", "GD", "FREQ"]
    #colors = ["tab:blue", "tab:green", "tab:red", "tab:orange", "midnightblue", "forestgreen", "firebrick", "goldenrod"]
    colors = [["tab:blue", "midnightblue", "black"], ["tab:green", "forestgreen", "lightgreen"], ["tab:orange", "goldenrod"], ["tab:red", "firebrick"]]
    markers = ["o", "^", "1", "p", "*", "+", "x", "D", "h"]
    style = ["-", "-", "--", "--", ":", ":"]
    patterns = [None, "//", None, None, None, None]
    #labelList = [["Baseline LRU QoS","Modded LRU QoS"]]
    xVals = []
    yVals = []
    
    for j, rdict in enumerate(dictList):
        #print(j)
        for i, policy in enumerate(pols):
         #   print(i)
            pts = sorted(rdict[policy], key=lambda x: x[0])
            #xs = [x/1024 for x,y in pts]
            xs = [x/1024 for x,y in pts]
            
            
            xs = [k+k*0.025+0.33*(j-0.5) for k in xs]
            print(xs)
            ys = [y/60000/60 for x,y in pts]
            print(ys)
            #xs = xs[:len(xs)//2]
            #ys = ys[:len(ys)//2]
            
            xVals.append(xs)
            yVals.append(ys)
            #print(policy, colors[j%2])
            #print(labelList[i][j])
            #ax.plot(xs, ys, label=labelList[i][j], linestyle=style[i*2%6], color=colors[j][i], marker=markers[i])
            ax.grid(zorder=0)
            ax.bar(xs, ys, 0.33, label=labelList[i][j], linestyle=style[j%3], color=colors[j][i], zorder=3, hatch=patterns[j]) #, marker=markers[i]
    
    ax.set_ylabel(ylabel)
    ax.set_xlabel(xlabel)
    
    plt.rcParams.update({'font.size': 22})
    ax.legend(bbox_to_anchor=(1,0.9), loc="right", columnspacing=1)
    #ax.legend(bbox_to_anchor=(1.5,.6), loc="right", columnspacing=1)
    ax.xaxis.set_major_locator(ticker.MultipleLocator(base=4))
    
    #ax.set_ylim(777, 782)
    
    
    savePath = os.path.join(save_path, "plots/" + plotname + ".pdf")
    #print(savePath)
    plt.savefig(savePath, bbox_inches="tight", format="pdf")
    #plt.savefig("myplot_cold.pdf")
    plt.close(fig)
    
def plot_results(dictList, save_path, labelList, pols, xlabel, ylabel, title, plotname):
    fig, ax = plt.subplots()
    plt.tight_layout()
    fig.set_size_inches(12,8)
    plt.grid()
    #pols = ["LRU", "GD", "FREQ"]
    #colors = ["tab:blue", "tab:green", "tab:red", "tab:orange", "midnightblue", "forestgreen", "firebrick", "goldenrod"]
    colors = [["tab:blue", "midnightblue", "black"], ["tab:green", "forestgreen", "lightgreen"], ["tab:orange", "goldenrod"], ["tab:red", "firebrick"], ["purple"], ["pink"]]
    markers = ["o", "^", "p", "*", "D", "h"]
    style = ["-", "-", "--", "--", ":", ":"]
    patterns = [None, "//", "++", None, None, None]
    #labelList = [["Baseline LRU QoS","Modded LRU QoS"]]
    xVals = []
    yVals = []
    
    for j, rdict in enumerate(dictList):
        #print(j)
        for i, policy in enumerate(pols):
         #   print(i)
            pts = sorted(rdict[policy], key=lambda x: x[0])
            #xs = [x/1024 for x,y in pts]
            xs = [x/1024 for x,y in pts]
            
            
            xs = [k+k*0.025+(j-0.5)*0.25 for k in xs]
            print(xs)
            ys = [y*100 for x,y in pts]
            print(ys)
            #xs = xs[:len(xs)//2]
            #ys = ys[:len(ys)//2]
            
            xVals.append(xs)
            yVals.append(ys)
            #print(policy, colors[j%2])
            #ax.plot(xs, ys, label=labelList[i][j], linestyle=style[i*2%6], color=colors[j][i], marker=markers[j])
            ax.grid(zorder=0)
            ax.bar(xs, ys, 0.25, label=labelList[i][j], linestyle=style[j%3], color=colors[j][i], zorder=3, hatch=patterns[j]) #, marker=markers[i]
    
    ax.set_ylabel(ylabel)
    ax.set_xlabel(xlabel)
    #ax.set_title(title)
    
    #ax.legend(bbox_to_anchor=(1.32,.5), loc="right", columnspacing=1)
    ax.legend(bbox_to_anchor=(1,.8), loc="right", columnspacing=1)
    
    ax.xaxis.set_major_locator(ticker.MultipleLocator(base=2))
    
    plt.rcParams.update({'font.size': 22})
    
    savePath = os.path.join(save_path, "plots/" + plotname + ".pdf")
    #print(savePath)
    plt.savefig(savePath, bbox_inches="tight", format="pdf")
    #plt.savefig("myplot_cold.pdf")
    plt.close(fig)
    
def plot_policies(dictList, save_path, labelList, pols, xlabel, ylabel, title, plotname):
    fig, ax = plt.subplots()
    plt.tight_layout()
    fig.set_size_inches(12,8)
    plt.grid()
    #pols = ["LRU", "GD", "FREQ"]
    #colors = ["tab:blue", "tab:green", "tab:red", "tab:orange", "midnightblue", "forestgreen", "firebrick", "goldenrod"]
    colors = [["tab:blue", "midnightblue", "black"], ["tab:green", "forestgreen", "lightgreen"], ["tab:orange", "goldenrod"], ["tab:red", "firebrick"], ["purple"], ["pink"]]
    markers = ["o", "^", "p", "*", "D", "h"]
    style = ["-", "-", "--", "--", ":", ":"]
    patterns = [None, "//", None, None, None, None]
    #labelList = [["Baseline LRU QoS","Modded LRU QoS"]]
    xVals = []
    yVals = []
    
    for j, rdict in enumerate(dictList):
        #print(j)
        for i, policy in enumerate(pols):
         #   print(i)
            pts = sorted(rdict[policy], key=lambda x: x[0])
            #xs = [x/1024 for x,y in pts]
            xs = [x/1024 for x,y in pts]
            
            
            xs = [k+k*0.025 for k in xs]
            print(xs)
            ys = [y*100 for x,y in pts]
            print(ys)
            #xs = xs[:len(xs)//2]
            #ys = ys[:len(ys)//2]
            
            xVals.append(xs)
            yVals.append(ys)
            #print(policy, colors[j%2])
            #print(labelList[i][j])
            ax.plot(xs, ys, label=labelList[i][j], linestyle=style[i*2%6], color=colors[j][i], marker=markers[i])
            #ax.bar(xs, ys, 0.33, label=labelList[i][j], linestyle=style[j%3], color=colors[j][i]) #, marker=markers[i]
    
    ax.set_ylabel(ylabel)
    ax.set_xlabel(xlabel)
    #ax.set_title(title)
    
    plt.rcParams.update({'font.size': 22})
    #ax.legend(bbox_to_anchor=(1.32,.5), loc="right", columnspacing=1)
    ax.legend(bbox_to_anchor=(1,0.9), loc="right", columnspacing=1)
    
    ax.xaxis.set_major_locator(ticker.MultipleLocator(base=2))
    
    savePath = os.path.join(save_path, "plots/" + plotname + ".pdf")
    #print(savePath)
    plt.savefig(savePath, bbox_inches="tight", format="pdf")
    #plt.savefig("myplot_cold.pdf")
    plt.close(fig)
    
def plot_overlay(dictList1, dictList2, save_path, labelList, pols, xlabel, ylabel, title, plotname):
    fig, ax = plt.subplots()
    plt.tight_layout()
    fig.set_size_inches(10,10)
    #pols = ["LRU", "GD", "FREQ"]
    #colors = ["tab:blue", "tab:green", "tab:red", "tab:orange", "midnightblue", "forestgreen", "firebrick", "goldenrod"]
    colors = [["tab:blue", "black", "midnightblue"], ["tab:green", "tab:purple", "lightgreen"], ["tab:orange", "goldenrod"], ["tab:red", "firebrick"]]
    markers = ["o", "^", "1", "p", "*", "+", "x", "D", "h"]
    style = ["-", "-", "--", "--", ":", ":"]
    #labelList = [["Baseline LRU QoS","Modded LRU QoS"]]
    xVals = []
    yVals = []
    
    for j, rdict in enumerate(dictList1):
        #print(j)
        for i, policy in enumerate(pols):
         #   print(i)
            pts = sorted(rdict[policy], key=lambda x: x[0])
            pts2 = sorted(dictList2[j][policy], key=lambda x: x[0])
            #xs = [x/1024 for x,y in pts]
            xs = [x/1024 for x,y in pts]
            xs2 = [x/1024 for x,y in pts2]
            
            #xs = [k+k*0.025+0.25*j for k in xs]
            
            ys = [y*100 for x,y in pts]
            ys2 = [y*100 for x,y in pts2]
            
            #xs = xs[:len(xs)//2]
            #ys = ys[:len(ys)//2]
            #xs2 = xs2[:len(xs2)//2]
            #ys2 = ys2[:len(ys2)//2]
            
            xVals.append(xs)
            yVals.append(ys)
            #print(policy, colors[j%2])
            #print(labelList[i][j])
            #ax2 = ax.twinx()
            ax.plot(xs2[::2], ys2[::2], label=labelList[0][j], linestyle=style[1*2%6], color=colors[j][1]) #, marker=markers[i]
            ax.plot(xs[::2], ys[::2], label=labelList[1][j], linestyle=style[i*2%6], color=colors[j][0]) #, marker=markers[i]
            #ax2.set_ylim(ax.get_ylim())
            #ax.bar(xs[::2], ys[::2], 0.25, label=labelList[i][j], linestyle=style[j%3], color=colors[j][i]) #, marker=markers[i]
    
    ax.set_ylabel(ylabel)
    #ax2.set_ylabel('Drop %')
    ax.set_xlabel(xlabel)
    ax.set_title(title)
    
    #ax.legend(bbox_to_anchor=(1.32,.5), loc="right", columnspacing=1)
    ax.legend(bbox_to_anchor=(1,.6), loc="right", columnspacing=1)
    #ax2.legend(bbox_to_anchor=(1,.6), loc="right", columnspacing=1)
    
    ax.xaxis.set_major_locator(ticker.MultipleLocator(base=1))
    #ax2.xaxis.set_major_locator(ticker.MultipleLocator(base=1))
    
    savePath = os.path.join(save_path, "plots/" + plotname)
    #print(savePath)
    plt.savefig(savePath, bbox_inches="tight")
    #plt.savefig("myplot_cold.pdf")
    plt.close(fig)    

def plot_speedup(dictList, save_path, labelList, pols, xlabel, ylabel, title, plotname, BLdict):
    fig, ax = plt.subplots()
    plt.tight_layout()
    fig.set_size_inches(12,8)
    plt.grid()
    #pols = ["LRU", "GD", "FREQ"]
    #colors = ["tab:blue", "tab:green", "tab:red", "tab:orange", "midnightblue", "forestgreen", "firebrick", "goldenrod"]
    colors = [["tab:green", "midnightblue", "black"], ["tab:green", "forestgreen", "lightgreen"], ["tab:orange", "goldenrod"], ["tab:red", "firebrick"]]
    markers = ["o", "^", "1", "p", "*", "+", "x", "D", "h"]
    style = ["-", "-", "--", "--", ":", ":"]
    patterns = [None, "//", None, None, None, None]
    #labelList = [["Baseline LRU QoS","Modded LRU QoS"]]
    xVals = []
    yVals = []
    
    for j, rdict in enumerate(dictList):
        for i, policy in enumerate(pols):
            pts = sorted(rdict[policy], key=lambda x: x[0])
            BLpts = sorted(BLdict[policy], key=lambda x: x[0])
            #xs = [x/1024 for x,y in pts]
            xs = [x/1024 for x,y in pts]
            
            
            xs = [k+k*0.025+0.33*(j-0.5) for k in xs]
            
            ys = [y for x,y in pts]
            BLys = [y for x,y in BLpts]
            
            print(ys[0], BLys[0])
            
            ys = [BLys[k]/(value) for k, value in enumerate(ys)]
            
            #xs = xs[:len(xs)//2]
            #ys = ys[:len(ys)//2]
            
            low = min(ys)
            high = max(ys)
            if low == high:
                plt.ylim(0.99, 1.01)
            else:
                plt.ylim([low-0.1*(high-low), high+0.1*(high-low)])
            xVals.append(xs)
            yVals.append(ys)
            #print(policy, colors[j%2])
            #print(labelList[i][j])
            #ax.plot(xs[::2], ys[::2], label=labelList[i][j], linestyle=style[i*2%6], color=colors[j][i]) #, marker=markers[i]
            ax.grid(zorder=0)
            ax.bar(xs, ys, 0.33, label=labelList[j], linestyle=style[j%3], color=colors[j][i], zorder=3, hatch=patterns[j]) #, marker=markers[i]
    
    ax.set_ylabel(ylabel)
    ax.set_xlabel(xlabel)
    #ax.set_title(title)
    
    plt.rcParams.update({'font.size': 22})
    ax.legend(bbox_to_anchor=(1,0.95), loc="right", columnspacing=1)
    #ax.legend(bbox_to_anchor=(1,.6), loc="right", columnspacing=1)
    
    ax.xaxis.set_major_locator(ticker.MultipleLocator(base=4))
    
    savePath = os.path.join(save_path, "plots/" + plotname + ".pdf")
    #print(savePath)
    plt.savefig(savePath, bbox_inches="tight", format="pdf")
    #plt.savefig("myplot_cold.pdf")
    plt.close(fig)

def get_info_from_file(filename):
    if "LONG-TTL" in filename:
        num_funcs, mem = filename[:-5][9:].split("-")
        policy = "LONG-TTL"
    else:
        policy, num_funcs, mem = filename[:-5].split("-")
    return policy, num_funcs, int(mem)

def load_data(path):
    with open(path, "r+b") as f:
        return pickle.load(f)
        
def plot_run(results_dict):
    #define each category of the values we are look at as dictionary of lists
    coldPer_tot_acc = defaultdict(list) #Cold start % over total accesses (misses + hits + drops)
    coldPer_srv_acc = defaultdict(list) #Cold start % over serviced accesses (misses + hits)
    eat_sum = defaultdict(list) #Total execution time spent on functions
    eat_with_drop = defaultdict(list) #Total Execution Time Counting the Increase due to dropped functions
    dropPer = defaultdict(list) #Drop Percentage over total accesses
    #dropLat = defaultdict(list) #Total execution time increased by drops vs all cold starts

    for mem in results_dict.keys(): #For each memory pool size
        #Define dictionaries of ints for each of the metrics we are tracking
        accesses_per_policy = defaultdict(int)
        misses_per_policy = defaultdict(int)
        drops_per_policy = defaultdict(int)
        eat_per_policy = defaultdict(int)
        eat_with_drop_per_policy = defaultdict(int)
        #drop_latency = defaultdict(int)
        
        for policy in results_dict[mem].keys(): #Separate all chosen policies
            analysis = results_dict[mem][policy]
            for func in analysis.keys(): #Iterate through the performance data of every function for a single memory pool and policy
                if func != "global": 
                    accesses_per_policy[policy] += analysis[func]["accesses"]
                    misses_per_policy[policy] += analysis[func]["misses"]
                    drops_per_policy[policy] += analysis[func]["dropped"]
                    #drop_latency[policy] += analysis[func]["dropped_latency"]
                    eat_per_policy[policy] += analysis[func]["eat"]
                    eat_with_drop_per_policy[policy] += analysis[func]["eat_with_drop"]

            coldPer_tot_acc[policy].append((mem , misses_per_policy[policy] / (accesses_per_policy[policy] + drops_per_policy[policy])))
            if accesses_per_policy[policy] == 0: #Check for division by 0
                coldPer_srv_acc[policy].append((mem , 0))
            else:
                coldPer_srv_acc[policy].append((mem , misses_per_policy[policy] / (accesses_per_policy[policy])))
            eat_sum[policy].append((mem , eat_per_policy[policy]))
            eat_with_drop[policy].append((mem , eat_with_drop_per_policy[policy]))
            dropPer[policy].append((mem , drops_per_policy[policy] / (accesses_per_policy[policy] + drops_per_policy[policy])))
            #dropLat[policy].append((mem , drop_latency[policy]))

    return coldPer_srv_acc, coldPer_tot_acc, eat_sum, dropPer, eat_with_drop#, dropLat

def plot_all(data_path):
    data = dict()
    for file in os.listdir(data_path):
        if  "LONG-TTL" not in file and file.endswith(".pckl") and "QoS" not in file and "QoSLARGE" not in file and "OVERALLQoS" not in file and "OVERALLQoSLARGE" not in file and "smallovertotal" not in file and "BIGovertotal" not in file:
            policy, num_funcs, mem = get_info_from_file(file)
            if args.mem_range_min <= mem <= args.mem_range_max:
                # policy: string
                # analysis: output from analyze_timings
                # capacity_misses: dict[func_name] = invocations_not_handled
                # len_trace: long
                tup = load_data(os.path.join(data_path, file))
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
        if "LONG-TTL" not in file and file.endswith(".pckl") and "QoSLRU" in file:
            policy, num_funcs, mem = get_info_from_file(file)
            if args.mem_range_min <= mem <= args.mem_range_max:
                tup = load_data(os.path.join(data_path, file))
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
        if  "LONG-TTL" not in file and file.endswith(".pckl") and "QoSLARGELRU" in file:
            policy, num_funcs, mem = get_info_from_file(file)
            if args.mem_range_min <= mem <= args.mem_range_max:
                tup = load_data(os.path.join(data_path, file))
                if len(tup) == 3:
                    policy, analysis, capacity_misses = tup
                else:
                    policy, analysis, capacity_misses, len_trace = tup
                if mem not in data:
                    data[mem] = dict()

                data[mem][policy] = analysis
    return plot_run(data)


if __name__ == "__main__":
    #Parse Command Line Arguments
    parser = argparse.ArgumentParser(description='Run Plotting')
    parser.add_argument("--dir1", type=str, required=False)
    parser.add_argument("--mem_small_alloc1", type=float, required=False)
    parser.add_argument("--mem_LARGE_alloc1", type=float, required=False)
    parser.add_argument("--mem_large_size1", type=int, required=False)
    parser.add_argument("--dir2", type=str, required=False)
    parser.add_argument("--mem_small_alloc2", type=float, required=False)
    parser.add_argument("--mem_LARGE_alloc2", type=float, required=False)
    parser.add_argument("--mem_large_size2", type=int, required=False)
    parser.add_argument("--dir3", type=str, required=False)
    parser.add_argument("--mem_small_alloc3", type=float, required=False)
    parser.add_argument("--mem_LARGE_alloc3", type=float, required=False)
    parser.add_argument("--mem_large_size3", type=int, required=False)
    parser.add_argument("--mem_range_min", type=int, required=False)
    parser.add_argument("--mem_range_max", type=int, required=False)
    parser.add_argument("--home_dir", type=str, required=False)
    args = parser.parse_args()
    
    #Set input directories
    path1 = args.dir1 + "/"
    path2 = args.dir2 + "/"
    path3 = args.dir3 + "/"
    
    #Check what values are different between the runs to narrow down what the data labels will be
    label1 = ""
    label2 = ""
    label3 = ""
    mem_sizes = [args.mem_large_size1,args.mem_large_size2,args.mem_large_size3]
    small_pool = [args.mem_small_alloc1,args.mem_small_alloc2,args.mem_small_alloc3] 
    large_pools = [args.mem_LARGE_alloc1,args.mem_LARGE_alloc2,args.mem_LARGE_alloc3]
    
    if small_pool[0] == 1: #Check if baseline run
        label1 = "Baseline"
    else: #Else it's a modded run and needs to be labeled with its split value   
        label1 += str(int(small_pool[0]*100)) + "-" + str(int(large_pools[0]*100)) + " Split"
    if small_pool[1] == 1: #Check if baseline run
        label2 = "Baseline"
    else: #Else it's a modded run and needs to be labeled with its split value   
        label2 += str(int(small_pool[1]*100)) + "-" + str(int(large_pools[1]*100)) + " Split"
    if small_pool[2] == 1: #Check if baseline run
        label3 = "Baseline"
    else: #Else it's a modded run and needs to be labeled with its split value   
        label3 += str(int(small_pool[2]*100)) + "-" + str(int(large_pools[2]*100)) + " Split"
        
    if len(mem_sizes) == len(set(mem_sizes)): #Check to see if there are no duplicates, if so, the mem size cutoffs need added to the labels of the modded runs
        if small_pool[0] != 1: #Check if modded run
            label1 += " " + str(mem_sizes[0])
        if small_pool[1] != 1: #Check if modded run
            label1 += " " + str(mem_sizes[1])
        if small_pool[2] != 1: #Check if modded run
            label1 += " " + str(mem_sizes[2])
    print(label1)
    
    generalLabels = [label1, label2, label3] #data labels to be used in the plotting
    #Load data for the overall run graphs (Big and Small Runs together)
    pckl1All = plot_all(path1)
    pckl2All = plot_all(path2)
    pckl3All = plot_all(path3)
    #Load data for the small run graphs
    pckl1QoS = plot_QoS(path1)
    pckl2QoS = plot_QoS(path2)
    pckl3QoS = plot_QoS(path3)
    #Load data for the big run graphs
    pckl1QoSlarge = plot_QoSlarge(path1)
    pckl2QoSlarge = plot_QoSlarge(path2)
    pckl3QoSlarge = plot_QoSlarge(path3)
    #Separate different metrics into their own list (All = Overall Run, QoS = Small Run, QoSLarge = Big run)
    coldStartsSrvAll = [pckl1All[0],pckl2All[0],pckl3All[0]] #Cold Starts over serviced accesses (does not include drops)
    coldStartsTotAll = [pckl1All[1],pckl2All[1],pckl3All[1]] #Cold Starts over total accesses (includes drops)
    eatsAll = [pckl1All[2],pckl2All[2],pckl3All[2]] #Total Execution time (does not include drops)
    eats_w_dropsAll = [pckl1All[4],pckl2All[4],pckl3All[4]] #Total Execution Time (Includes Drops and Models them as cold starts)
    dropsAll = [pckl1All[3],pckl2All[3],pckl3All[3]] #Drops over total accesses
    #QoS Data
    coldStartsSrvQoS = [pckl1QoS[0],pckl2QoS[0],pckl3QoS[0]] #Cold Starts over serviced accesses (does not include drops)
    coldStartsTotQoS = [pckl1QoS[1],pckl2QoS[1],pckl3QoS[1]] #Cold Starts over total accesses (includes drops)
    eatsQoS = [pckl1QoS[2],pckl2QoS[2],pckl3QoS[2]] #Total Execution time (does not include drops)
    eats_w_dropsQoS = [pckl1QoS[4],pckl2QoS[4],pckl3QoS[4]] #Total Execution Time (Includes Drops and Models them as cold starts)
    dropsQoS = [pckl1QoS[3],pckl2QoS[3],pckl3QoS[3]] #Drops over total accesses
    #QoS Large Data
    coldStartsSrvQoSlarge = [pckl1QoSlarge[0],pckl2QoSlarge[0],pckl3QoSlarge[0]] #Cold Starts over serviced accesses (does not include drops)
    coldStartsTotQoSlarge = [pckl1QoSlarge[1],pckl2QoSlarge[1],pckl3QoSlarge[1]] #Cold Starts over total accesses (includes drops)
    eatsQoSlarge = [pckl1QoSlarge[2],pckl2QoSlarge[2],pckl3QoSlarge[2]] #Total Execution time (does not include drops)
    eats_w_dropsQoSlarge = [pckl1QoSlarge[4],pckl2QoSlarge[4],pckl3QoSlarge[4]] #Total Execution Time (Includes Drops and Models them as cold starts)
    dropsQoSlarge = [pckl1QoSlarge[3],pckl2QoSlarge[3],pckl3QoSlarge[3]] #Drops over total accesses
    
    save_pth = args.home_dir+"/" #Set save path
    
    #plot overall run data
    plot_results(coldStartsTotAll, save_pth, generalLabels, ["LRU"], "Memory (GB)", "Cold Start %", "Cold Start % for Total Accesses", "ColdStartForTotalAll")
    plot_results(coldStartsSrvAll, save_pth, generalLabels, ["LRU"], "Memory (GB)", "Cold Start %", "Cold Start % for Serviceable Accesses", "ColdStartForServAll")
    plot_results(dropsAll, save_pth, generalLabels, ["LRU"], "Memory (GB)", "Dropped %", "Dropped % for Total Accesses", "DropsAll")
    plot_speedup([pckl1All[2],pckl2All[2]], "./", generalLabels, ["LRU"], "Memory (GB)", "Speedup Ratio", "Speedup for Modded vs Baseline", "SpeedupAll", pckl3All[2])
    plot_speedup([pckl1All[3],pckl2All[3]], "./", generalLabels, ["LRU"], "Memory (GB)", "Speedup Ratio", "Speedup for Modded vs Baseline", "SpeedupAll", pckl3All[3])
    
    #plot Small Run data
    plot_results(coldStartsTotQoS, save_pth, generalLabels, ["LRU"], "Memory (GB)", "Cold Start %", "Cold Start % for Total Accesses", "ColdStartForTotalQoS")
    plot_results(coldStartsSrvQoS, save_pth, generalLabels, ["LRU"], "Memory (GB)", "Cold Start %", "Cold Start % for Serviceable Accesses", "ColdStartForServQoS")
    plot_results(dropsQoS, save_pth, generalLabels, ["LRU"], "Memory (GB)", "Dropped %", "Dropped % for Total Accesses", "DropsQoS")
    
    #plot Big Run data
    plot_results(coldStartsTotQoSlarge, save_pth, generalLabels, ["LRU"], "Memory (GB)", "Cold Start %", "Cold Start % for Total Accesses", "ColdStartForTotalQoSlarge")
    plot_results(coldStartsSrvQoSlarge, save_pth, generalLabels, ["LRU"], "Memory (GB)", "Cold Start %", "Cold Start % for Serviceable Accesses", "ColdStartForServQoSlarge")
    plot_results(dropsQoSlarge, save_pth, generalLabels, ["LRU"], "Memory (GB)", "Dropped %", "Dropped % for Total Accesses", "DropsQoSlarge")
    

