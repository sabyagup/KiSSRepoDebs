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
            ax.bar(xs[::2], ys[::2], 0.33, label=labelList[i][j], linestyle=style[j%3], color=colors[j][i], zorder=3, hatch=patterns[j]) #, marker=markers[i]
    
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
    fig.set_size_inches(12,9)
    plt.grid()
    #pols = ["LRU", "GD", "FREQ"]
    #colors = ["tab:blue", "tab:green", "tab:red", "tab:orange", "midnightblue", "forestgreen", "firebrick", "goldenrod"]
    colors = [["tab:blue", "midnightblue", "black", "lightblue"], ["tab:green", "forestgreen", "lightgreen", "darkgreen"], ["tab:orange", "goldenrod"], ["tab:red", "firebrick"], ["purple"], ["pink"]]
    markers = ["o", "^", "p", "*", "D", "h"]
    style = ["-", "-", "--", "--", ":", ":", "dashdot", "dashdot"]
    patterns = [None, "//", None, None, None, None]
    #labelList = [["Baseline LRU QoS","Modded LRU QoS"]]
    xVals = []
    yVals = []
    
    for j, rdict in enumerate(dictList):
        if j == 5 or j==4 or j==3 or j==2:
            continue
        #print(j)
        for i, policy in enumerate(pols):
         #   print(i)
            pts = sorted(rdict[policy], key=lambda x: x[0])
            #xs = [x/1024 for x,y in pts]
            xs = [x/1024 for x,y in pts]
            
            
            #xs = [k+k*0.025+(j-0.5)*0.33 for k in xs]
            xs = [k+k*0.025 for k in xs]
            ys = [y*100 for x,y in pts]
            #xs = xs[:len(xs)//2]
            #ys = ys[:len(ys)//2]
            
            xVals.append(xs)
            yVals.append(ys)
            #print(policy, colors[j%2])
            ax.plot(xs, ys, label=labelList[i][j], linestyle=style[i*2%6], color=colors[j][i], marker=markers[j])
            ax.grid(zorder=0)
            #ax.bar(xs, ys, 0.33, label=labelList[i][j], linestyle=style[j%3], color=colors[j][i], zorder=3, hatch=patterns[j]) #, marker=markers[i]
    
    ax.set_ylabel(ylabel)
    ax.set_xlabel(xlabel)
    #ax.set_title(title)
    
    #ax.legend(bbox_to_anchor=(1.32,.5), loc="right", columnspacing=1)
    ax.legend(bbox_to_anchor=(1,.6), loc="right", columnspacing=1)
    
    ax.xaxis.set_major_locator(ticker.MultipleLocator(base=2))
    #ax.set_ylim(0,100)
    
    plt.rcParams.update({'font.size': 25})
    
    savePath = os.path.join(save_path, "plots/" + plotname + ".pdf")
    #print(savePath)
    plt.savefig(savePath, bbox_inches="tight", format="pdf")
    #plt.savefig("myplot_cold.pdf")
    plt.close(fig)
    
def plot_serviced(dictList, save_path, labelList, pols, xlabel, ylabel, title, plotname):
    fig, ax = plt.subplots()
    plt.tight_layout()
    fig.set_size_inches(15,11)
    plt.grid()
    #pols = ["LRU", "GD", "FREQ"]
    #colors = ["tab:blue", "tab:green", "tab:red", "tab:orange", "midnightblue", "forestgreen", "firebrick", "goldenrod"]
    colors = [["tab:blue", "midnightblue", "black", "lightblue"], ["tab:green", "forestgreen", "lightgreen", "darkgreen"], ["tab:orange", "goldenrod","brown"], ["tab:red", "firebrick","pink","lightred"], ["purple"], ["pink"]]
    markers = ["o", "^", "p", "*", "D", "h"]
    style = ["-", "-", "--", "--", ":", ":", "dashdot", "dashdot"]
    patterns = [None, "//", None, None, None, None]
    #labelList = [["Baseline LRU QoS","Modded LRU QoS"]]
    xVals = []
    yVals = []
    
    for j, rdict in enumerate(dictList):
        if j == 5 or j==4or j==3 or j==2:
            continue
        #print(j)
        for i, policy in enumerate(pols):
         #   print(i)
            pts = sorted(rdict[policy], key=lambda x: x[0])
            #xs = [x/1024 for x,y in pts]
            xs = [x/1024 for x,y in pts]
            
            
            #xs = [k+k*0.025+(j-0.5)*0.33 for k in xs]
            xs = [k+k*0.025 for k in xs]
            ys = [100-y*100 for x,y in pts]
            #xs = xs[:len(xs)//2]
            #ys = ys[:len(ys)//2]
            
            xVals.append(xs)
            yVals.append(ys)
            #print(policy, colors[j%2])
            ax.plot(xs, ys, label=labelList[i][j], linestyle=style[i*2%6], color=colors[j][i], marker=markers[j])
            ax.grid(zorder=0)
            #ax.bar(xs, ys, 0.33, label=labelList[i][j], linestyle=style[j%3], color=colors[j][i], zorder=3, hatch=patterns[j]) #, marker=markers[i]
    
    ax.set_ylabel(ylabel)
    ax.set_xlabel(xlabel)
    #ax.set_title(title)
    
    #ax.legend(bbox_to_anchor=(1.32,.5), loc="right", columnspacing=1)
    ax.legend(bbox_to_anchor=(1,.5), loc="right", columnspacing=1)
    
    ax.xaxis.set_major_locator(ticker.MultipleLocator(base=2))
    #ax.set_ylim(0,100)
    
    plt.rcParams.update({'font.size': 25})
    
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
    ax.legend(bbox_to_anchor=(1,0.6), loc="right", columnspacing=1)
    
    ax.xaxis.set_major_locator(ticker.MultipleLocator(base=2))
    
    savePath = os.path.join(save_path, "plots/" + plotname + ".pdf")
    #print(savePath)
    plt.savefig(savePath, bbox_inches="tight", format="pdf")
    #plt.savefig("myplot_cold.pdf")
    plt.close(fig)
    
def plot_overlay(dictList1, dictList2, save_path, labelList, pols, xlabel, ylabel, title, plotname):
    fig, ax = plt.subplots()
    plt.tight_layout()
    fig.set_size_inches(12,8)
    plt.grid()
    #pols = ["LRU", "GD", "FREQ"]
    #colors = ["tab:blue", "tab:green", "tab:red", "tab:orange", "midnightblue", "forestgreen", "firebrick", "goldenrod"]
    colors = [["tab:blue", "black", "midnightblue"], ["tab:green", "tab:purple", "lightgreen"], ["tab:orange", "goldenrod"], ["tab:red", "firebrick"]]
    markers = ["o", "^", "1", "p", "*", "+", "x", "D", "h"]
    style = ["-", "-", "--", "--", ":", ":"]
    patterns = [None, "//", None, None, None, None]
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
    
    plt.rcParams.update({'font.size': 22})
    #ax.legend(bbox_to_anchor=(1.32,.5), loc="right", columnspacing=1)
    ax.legend(bbox_to_anchor=(1,.6), loc="right", columnspacing=1)
    #ax2.legend(bbox_to_anchor=(1,.6), loc="right", columnspacing=1)
    
    ax.xaxis.set_major_locator(ticker.MultipleLocator(base=1))
    #ax2.xaxis.set_major_locator(ticker.MultipleLocator(base=1))
    
    savePath = os.path.join(save_path, "plots/" + plotname + ".pdf")
    #print(savePath)
    plt.savefig(savePath, bbox_inches="tight", format="pdf")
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
            
            
            xs = [k+k*0.025+0.25*j for k in xs]
            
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
            ax.bar(xs, ys, 0.6, label=labelList[j], linestyle=style[j%3], color=colors[j][i], zorder=3, hatch=patterns[j]) #, marker=markers[i]
    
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
    eat_cold = defaultdict(list)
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
        eat_cold_per_policy = defaultdict(int)
        #drop_latency = defaultdict(int)
        averaged_result_dict = dict()
        prcntIncPer = defaultdict(int)
        
        
        # if mem <= 50000:
        for policy in results_dict[mem].keys():
            analysis = results_dict[mem][policy]
            for func in analysis.keys():
                if func != "global":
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
            eat_cold[policy].append((mem, analysis["global"]["summed_cold"] / (analysis["global"]["summed_eat"]+0.0000000001)))
            dropPer[policy].append((mem , drops_per_policy[policy] / (accesses_per_policy[policy] + drops_per_policy[policy])))
            #dropLat[policy].append((mem , drop_latency[policy]))
            #dropLat[policy].append((mem , analysis["global"]["wted_increase"]))

    #pth = os.path.join(plot_dir, "cold_drop_mem-{}.pdf".format(num_funcs))
    #pth = os.path.join(plot_dir, "QoS_cold_drop_mem-{}.pdf".format(num_funcs))
    #pth = os.path.join(plot_dir, "QoSLARGE_cold_drop_mem-{}.pdf".format(num_funcs))
    return coldPer_srv_acc, coldPer_tot_acc, eat_sum, dropPer, eat_with_drop, eat_cold#, dropLat

def plot_all(data_path):
    data = dict()
    for file in os.listdir(data_path):
        if  "LONG-TTL" not in file and file.endswith(".pckl") and "QoS" not in file and "QoSLARGE" not in file and "OVERALLQoS" not in file and "OVERALLQoSLARGE" not in file and "smallovertotal" not in file and "BIGovertotal" not in file:
        #if filt in file and "b" in file and "LONG-TTL" not in file and file.endswith(".pckl") and "QoS" in file:
        #if filt in file and "b" in file and "LONG-TTL" not in file and file.endswith(".pckl") and "QoSLARGE" in file:
            #print(file)
            policy, num_funcs, mem = get_info_from_file(file)
            if 2000 <= mem <= 24500:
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
            if 2000 <= mem <= 24500:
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
            if 2000 <= mem <= 24500:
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
'''
bl_path = "./huawei2023-day_11_12_13-55U-300RF-paper-Baseline/"
spl80_20pth = "./huawei2023-day_11_12_13-55U-300RF-paper-80_20/"
spl70_30pth = "./huawei2023-day_11_12_13-55U-300RF-paper-70_30/"
spl90_10pth = "./huawei2023-day_11_12_13-55U-300RF-paper-90_10/"
spl60_40pth = "./huawei2023-day_11_12_13-55U-300RF-paper-70_30/"
spl50_50pth = "./huawei2023-day_11_12_13-55U-300RF-paper-70_30/"
'''
bl_path = "./Azure-paper-Baseline/"
spl80_20pth = "./Azure-paper-80_20/"
spl70_30pth = "./Azure-paper-70_30/"
spl90_10pth = "./Azure-paper-90_10/"
spl60_40pth = "./Demo-Azure-Baseline/"
spl50_50pth = "./Demo-Azure-Baseline/"

#Assign c
pckl1All = plot_all(bl_path)
pckl2All = plot_all(spl80_20pth)
pckl3All = plot_all(spl70_30pth)
pckl4All = plot_all(spl60_40pth)
pckl5All = plot_all(spl50_50pth)
pckl6All = plot_all(spl90_10pth)



coldStartsTotAll = [pckl1All[1],pckl2All[1],pckl3All[1],pckl6All[1],pckl4All[1],pckl5All[1]]
coldStartsSrvAll = [pckl1All[0],pckl2All[0],pckl3All[0],pckl6All[0],pckl4All[0],pckl5All[0]]
eatsAll = [pckl1All[2],pckl2All[2],pckl3All[2],pckl6All[2]]
eats_w_dropsAll = [pckl1All[4],pckl2All[4],pckl3All[4],pckl6All[4]]
dropsAll = [pckl1All[3],pckl2All[3],pckl3All[3],pckl6All[3],pckl4All[3],pckl5All[3]]
eat_cold = [pckl1All[5],pckl2All[5],pckl3All[5],pckl6All[5],pckl4All[5],pckl5All[5]]
#dropLatency = [pckl1All[5],pckl2All[5]]



pckl1QoS = plot_QoS(bl_path)
pckl2QoS = plot_QoS(spl80_20pth)
pckl3QoS = plot_QoS(spl70_30pth)
pckl4QoS = plot_QoS(spl90_10pth)
pckl5QoS = plot_QoS(spl60_40pth)
pckl6QoS = plot_QoS(spl50_50pth)
coldStartsTotQoS = [pckl1QoS[1],pckl2QoS[1],pckl3QoS[1],pckl4QoS[1],pckl5QoS[1],pckl6QoS[1]]
coldStartsSrvQoS = [pckl1QoS[0],pckl2QoS[0],pckl3QoS[0],pckl4QoS[0],pckl5QoS[0],pckl6QoS[0]]
eatsQoS = [pckl1QoS[2],pckl4QoS[2],pckl3QoS[2],pckl4QoS[2]]
eats_w_dropsQoS = [pckl1QoS[4],pckl2QoS[4],pckl3QoS[4],pckl4QoS[4]]
dropsQoS = [pckl1QoS[3],pckl2QoS[3],pckl3QoS[3],pckl4QoS[3],pckl5QoS[3],pckl6QoS[3]]
eat_coldQoS = [pckl1QoS[0],pckl2QoS[0],pckl3QoS[0],pckl4QoS[0],pckl5QoS[0],pckl6QoS[0]]

pckl1QoSlarge = plot_QoSlarge(bl_path)
pckl2QoSlarge = plot_QoSlarge(spl80_20pth)
pckl3QoSlarge = plot_QoSlarge(spl70_30pth)
pckl4QoSlarge = plot_QoSlarge(spl90_10pth)
pckl5QoSlarge = plot_QoSlarge(spl60_40pth)
pckl6QoSlarge = plot_QoSlarge(spl50_50pth)
coldStartsTotQoSlarge = [pckl1QoSlarge[1],pckl2QoSlarge[1],pckl3QoSlarge[1],pckl4QoSlarge[1],pckl5QoSlarge[1],pckl6QoSlarge[1]]
coldStartsSrvQoSlarge = [pckl1QoSlarge[0],pckl2QoSlarge[0],pckl3QoSlarge[0],pckl4QoSlarge[0],pckl5QoSlarge[0],pckl6QoSlarge[0]]
eatsQoSlarge = [pckl1QoSlarge[2],pckl4QoSlarge[2],pckl3QoSlarge[2],pckl4QoSlarge[2]]
eats_w_dropsQoSlarge = [pckl1QoSlarge[4],pckl2QoSlarge[4],pckl3QoSlarge[4],pckl4QoSlarge[4]]
dropsQoSlarge = [pckl1QoSlarge[3],pckl2QoSlarge[3],pckl3QoSlarge[3],pckl4QoSlarge[3],pckl5QoSlarge[3],pckl6QoSlarge[3]]
eat_coldQoSlarge = [pckl1QoSlarge[0],pckl2QoSlarge[0],pckl3QoSlarge[0],pckl4QoSlarge[0],pckl5QoSlarge[0],pckl6QoSlarge[0]]

policies = [pckl1All[0],pckl2All[0],pckl3All[0]]

#dump_csv(pckl1QoSlarge, ["Baseline_Cold_Start_%_Over_Serviceable_Accesses.csv", "Baseline_Cold_Start_%_Over_Total_Accesses.csv", "Baseline_Total_Execution_Time.csv", "Baseline_Total_Execution_Time_with_Drops.csv",  "Baseline_Drops_%_Over_Total_Accesses.csv"])
#dump_csv(pckl2QoSlarge, ["Modded_Cold_Start_%_Over_Serviceable_Accesses.csv", "Modded_Cold_Start_%_Over_Total_Accesses.csv", "Modded_Total_Execution_Time.csv", "Modded_Total_Execution_Time_with_Drops.csv", "Modded_Drops_%_Over_Total_Accesses.csv"])

generalLabels = [["Baseline", "80-20 KiSS", "70-30 KiSS", "90-10 KiSS", "60-40 Split LRU", "50-50 Split"],["Baseline GD", "80-20 Split GD", "70-30 Split GD", "90-10 Split GD"],["Baseline FREQ", "80-20 Split FREQ", "70-30 Split FREQ", "90-10 Split FREQ"],["Baseline TTL", "80-20 Split TTL", "70-30 Split TTL", "90-10 Split TTL"]]
polyLabels = [["Baseline LRU", "KiSS LRU", "70-30 KiSS", "90-10 KiSS", "60-40 Split LRU", "50-50 Split"],["Baseline GD", "KiSS GD", "70-30 Split GD", "90-10 Split GD"],["Baseline FREQ", "KiSS FREQ", "70-30 Split FREQ", "90-10 Split FREQ"],["Baseline TTL", "KiSS TTL", "70-30 Split TTL", "90-10 Split TTL"]]
#generalLabels = [["85th Percentile", "75th Percentile", "65th Percentile", "55th Percentile", "45th Percentile", "35th Percentile"],["95th Percentile GD", "85th Percentile GD", "70-30 SplitGD", "90-10 SplitGD"],["95th Percentile FREQ", "85th Percentile FREQ", "70-30 SplitFREQ", "90-10 SplitFREQ"]]
overlaybles = [["Baseline Cold Start %", "Modded Cold Start %"],["Baseline Drop %", "Modded Drop %"]]

#plot_results(coldStartsTotAll, "./", generalLabels, ["LRU"], "Memory (GB)", "Cold Start %", "Cold Start % for Total Accesses", "ColdStartForTotalAll")
plot_results(coldStartsSrvAll, "./", generalLabels, ["LRU","GD","FREQ","TTL"], "Memory (GB)", "Cold Start %", "Cold Start % for Serviceable Accesses", "Cold_Start")
plot_results(coldStartsSrvAll, "./", polyLabels, ["LRU","GD","FREQ","TTL"], "Memory (GB)", "Cold Start %", "Cold Start % for Serviceable Accesses", "Cold_Start")
plot_serviced(dropsAll, "./", polyLabels, ["LRU","GD","FREQ","TTL"], "Memory (GB)", "Serviced Requests %", "Serviced Requests % for Total Accesses", "Serviced")
plot_results(eat_cold, "./", polyLabels, ["LRU","GD","FREQ","TTL"], "Memory (GB)", "Cold EAT %", "Cold Start % for Serviceable Accesses", "Cold_EAT")
#plot_speedup(eatsAll, "./", generalLabels, ["LRU"], "Memory (GB)", "Speedup Ratio", "Speedup for Modded vs Baseline", "SpeedupAll", pckl1All[2])
#plot_speedup([eats_w_dropsAll[1]], "./", ["KiSS Policy"], ["LRU"], "Memory (GB)", "Speedup Ratio", "Speedup for Modded vs Baseline with Dropped Functions Included", "SpeedupWithDropsAll", eats_w_dropsAll[0])

#plot_results(coldStartsTotQoS, "./", generalLabels, ["LRU"], "Memory (GB)", "Cold Start %", "Cold Start % for Total Accesses for Small Containers", "ColdStartForTotalQoS")
plot_results(coldStartsSrvQoS, "./", polyLabels, ["LRU","GD","FREQ","TTL"], "Memory (GB)", "Cold Start %", "Cold Start % for Serviceable Accesses for Small Containers", "Cold_Start_QoS")
plot_serviced(dropsQoS, "./", polyLabels, ["LRU","GD","FREQ","TTL"], "Memory (GB)", "Serviced Requests %", "Serviced Requests % for Total Accesses for Small Containers", "Serviced_QoS")
plot_results(eat_coldQoS, "./", polyLabels, ["LRU","GD","FREQ","TTL"], "Memory (GB)", "Cold EAT %", "Cold Start % for Serviceable Accesses", "Cold_EAT_QoS")
#plot_speedup(eatsQoS, "./", generalLabels, ["LRU"], "Memory (GB)", "Speedup Ratio", "Speedup for Modded vs Baseline for Small Containers", "SpeedupQoS", pckl1QoS[2])
#plot_speedup([eats_w_dropsQoS[1]], "./", ["KiSS Policy"], ["LRU"], "Memory (GB)", "Speedup Ratio", "Speedup with Dropped Functions Included for Modded vs Baseline for Small Containers", "SpeedupWithDropsQoS", eats_w_dropsQoS[0])

#plot_results(coldStartsTotQoSlarge, "./", generalLabels, ["LRU"], "Memory (GB)", "Cold Start %", "Cold Start % for Total Accesses for Big Containers", "ColdStartForTotalQoSlarge")
plot_results(coldStartsSrvQoSlarge, "./", polyLabels, ["LRU","GD","FREQ","TTL"], "Memory (GB)", "Cold Start %", "Cold Start % for Serviceable Accesses for Big Containers", "Cold_Start_QoSlarge")
plot_serviced(dropsQoSlarge, "./", generalLabels, ["LRU","GD","FREQ","TTL"], "Memory (GB)", "Serviced Requests %", "Serviced Requests % for Total Accesses for Big Containers", "Serviced_QoSlarge")
plot_results(eat_coldQoSlarge, "./", generalLabels, ["LRU","GD","FREQ","TTL"], "Memory (GB)", "Cold EAT %", "Cold Start % for Serviceable Accesses", "Cold_EAT_QoSlarge")
#plot_speedup(eatsQoSlarge, "./", generalLabels, ["LRU"], "Memory (GB)", "Speedup Ratio", "Speedup for Modded vs Baseline for Big Containers", "SpeedupQoSlarge", pckl1QoSlarge[2])
#plot_speedup([eats_w_dropsQoSlarge[1]], "./", ["KiSS Policy"], ["LRU"], "Memory (GB)", "Speedup Ratio", "Speedup with Dropped Functions Included for Modded vs Baseline for Big Containers", "SpeedupWithDropsQoSlarge", eats_w_dropsQoSlarge[0])

#plot_eat(eats_w_dropsQoSlarge, "./", generalLabels, ["LRU"], "Memory (GB)", "Total Execution Time (Hours)", "Time Added Due to Drops", "DropLatency")
#plot_policies(policies, "./", [["LRU Baseline", "LRU KiSS"],["GD Baseline", "GD KiSS"],["FREQ Baseline", "FREQ KiSS"]], ["LRU", "GD", "FREQ"], "Memory (GB)", "Cold Start %", "Cold Start % for Serviceable Accesses", "Policies")
#plot_speedup([dropLatency[1]], "./", ["KiSS Policy"], ["LRU"], "Memory (GB)", "Speedup Ratio", "Speedup with Dropped Functions Included for Modded vs Baseline for Big Containers", "SpeedupWithDropPenalty", dropLatency[0])

'''
plot_overlay(dropsAll[0:2], coldStartsTotAll[0:2], "./", overlaybles, ["LRU"], "Memory (GB)", "Cold Start % and Drop %", "Cold Start and Drop % for Total Accesses", "overlaidAll")
plot_overlay(dropsQoS[0:2], coldStartsTotQoS[0:2], "./", overlaybles, ["LRU"], "Memory (GB)", "Cold Start % and Drop %", "Cold Start and Drop % for Total Accesses for Small C", "overlaidQoS")
plot_overlay(dropsQoSlarge[0:2], coldStartsTotQoSlarge[0:2], "./", overlaybles, ["LRU"], "Memory (GB)", "Cold Start % and Drop %", "Cold Start and Drop % for Total Accesses for Big C", "overlaidQoSlarge")
'''