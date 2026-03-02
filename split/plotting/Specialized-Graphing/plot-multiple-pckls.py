from collections import defaultdict
import numpy as np
import multiprocessing as mp
import pickle
from collections import defaultdict
import os
from pprint import pprint
import numpy.ma as ma

import matplotlib.ticker as ticker

import matplotlib as mpl
mpl.rcParams.update({'font.size': 14})
mpl.use('Agg')
import matplotlib.pyplot as plt
import argparse
#.........................................................................................................................................................................................
efname = "392-b-old"

def plot_results_cold(dictList, save_path):
    fig, ax = plt.subplots()
    plt.tight_layout()
    fig.set_size_inches(10,10)
    pols = ["LRU", "GD", "FREQ"]
    #colors = ["tab:blue", "tab:green", "tab:red", "tab:orange", "midnightblue", "forestgreen", "firebrick", "goldenrod"]
    colors = [["tab:blue", "midnightblue", "black"], ["tab:green", "forestgreen", "lightgreen"]]
    markers = ["o", "^", "1", "p", "*", "+", "x", "D", "h"]
    style = ["-", "-", "--", "--", ":", ":"]
    labelList = [["BaselineLRU", "80-20 SplitLRU", "75-25 SplitLRU", "90-10 SplitLRU"],["BaselineGD", "80-20 SplitGD", "75-25 SplitGD", "90-10 SplitGD"],["BaselineFREQ", "80-20 SplitFREQ", "75-25 SplitFREQ", "90-10 SplitFREQ"]]
    #labelList = [["Baseline LRU QoS","Modded LRU QoS"]]
    xVals = []
    yVals = []
    
    for j, rdict in enumerate(dictList):
        #pprint(rdict)
        for i, policy in enumerate(pols):
            pts = sorted(rdict[policy], key=lambda x: x[0])
            #xs = [x/1024 for x,y in pts]
            xs = [x/1024 for x,y in pts]
            
            xs = [k+k*0.025+0.3*j for k in xs]
            
            ys = [y*100 for x,y in pts]
            
            xs = xs[:len(xs)//2]
            ys = ys[:len(ys)//2]
            
            xVals.append(xs)
            yVals.append(ys)
            print(policy, colors[j%2])
            print(labelList[i][j])
            ax.plot(xs[::2], ys[::2], label=labelList[i][j], linestyle=style[i*2%6], color=colors[j][i]) #, marker=markers[i]
            #ax.bar(xs[::2], ys[::2], 0.3, label=labelList[i][j], linestyle=style[j%3], color=colors[j%6]) #, marker=markers[i]
    
    ax.set_ylabel("% Cold Starts")
    ax.set_xlabel("Memory (GB)")
    ax.set_title("% Cold Starts vs Memory (GB) for Baseline and Modded Policies of Various Policies")
    
    #ax.legend(bbox_to_anchor=(1.32,.5), loc="right", columnspacing=1)
    ax.legend(bbox_to_anchor=(1,.6), loc="right", columnspacing=1)
    
    ax.xaxis.set_major_locator(ticker.MultipleLocator(base=1))
    
    savePath = os.path.join(save_path, "plots/ColdStarts" + efname)
    print(savePath)
    plt.savefig(savePath, bbox_inches="tight")
    #plt.savefig("myplot_cold.pdf")
    plt.close(fig)
    
def plot_results_mem(dictList, save_path):
    fig, ax = plt.subplots()
    plt.tight_layout()
    fig.set_size_inches(15,3)
    pols = ["LRU","GD","FREQ"]
    #colors = ["tab:blue", "tab:green", "tab:red", "tab:orange", "midnightblue", "forestgreen", "firebrick", "goldenrod"]
    colors = [["tab:blue", "midnightblue", "black"], ["tab:green", "forestgreen", "lightgreen"]]
    markers = ["o", "^", "1", "p", "*", "+", "x", "D", "h"]
    style = ["-", "-", "--", "--", ":", ":"]
    labelList = [["BaselineLRU", "80-20 SplitLRU", "75-25 SplitLRU", "90-10 SplitLRU"],["BaselineGD", "80-20 SplitGD", "75-25 SplitGD", "85-25 SplitGD"],["BaselineFREQ", "80-20 SplitFREQ", "75-25 SplitFREQ", "85-25 SplitFREQ"]]
    #labelList = [["Baseline LRU QoS","Modded LRU QoS"]]
    xVals = []
    yVals = []
    
    for j, rdict in enumerate(dictList):
        #pprint(rdict)
        for i, policy in enumerate(pols):
            pts = sorted(rdict[policy], key=lambda x: x[0])
            xs = [x/1024 for x,y in pts]
            #xs = [x/1024 for x,y in pts]
            ys = [y*100 for x,y in pts]
            
            
            xVals.append(xs)
            yVals.append(ys)
            
            #xs = xs[:len(xs)//2]
            #ys = ys[:len(ys)//2]
            
            #xs = [k+k*0.025+0.3*j for k in xs]
            
            print(policy, colors[j%2])
            print(labelList[i][j])
            ax.plot(xs[::4], ys[::4], label=labelList[i][j], linestyle=style[i*2], color=colors[j][i]) #, marker=markers[i]
            #ax.bar(xs[::2], ys[::2], 0.3, label=labelList[i][j], linestyle=style[j%3], color=colors[j%8]) #, marker=markers[i]
            
    ax.set_ylabel("% Increase in Execution Time")
    ax.set_xlabel("Memory (GB)")
    ax.set_title("% Increase in Execution Time vs Memory (GB) for Baseline and Modded Policies of Various Splits")

    ax.xaxis.set_major_locator(ticker.MultipleLocator(base=1))

    ax.legend(bbox_to_anchor=(1.32,.5), loc="right", columnspacing=1)
    #ax.legend(bbox_to_anchor=(1,.6), loc="right", columnspacing=1)
    
    savePath = os.path.join(save_path, "plots/MemUtilization" + efname)
    print(savePath)
    ax.set_ylim(0,None)
    plt.savefig(savePath, bbox_inches="tight")
    #plt.savefig("myplot.pdf")
    plt.close(fig)
    
    
with open('bl-392-b-oldColdStarts.pckl', 'rb') as f:
    loaded_dict1 = pickle.load(f)
with open('ma-392-b-old-80_20spl-109pColdStarts.pckl', 'rb') as f:
    loaded_dict2 = pickle.load(f)
with open('ma-392-b-old-75_25spl-109pColdStarts.pckl', 'rb') as f:
    loaded_dict3 = pickle.load(f)
with open('ma-392-b-old-90_10spl-109pColdStarts.pckl', 'rb') as f:
    loaded_dict4 = pickle.load(f)

with open('bl-392-b-oldMem.pckl', 'rb') as f:
    loaded_dict5 = pickle.load(f)
with open('ma-392-b-old-80_20spl-109pMem.pckl', 'rb') as f:
    loaded_dict6 = pickle.load(f)
with open('ma-392-b-old-75_25spl-109pMem.pckl', 'rb') as f:
    loaded_dict7 = pickle.load(f)
with open('ma-392-b-old-90_10spl-109pMem.pckl', 'rb') as f:
    loaded_dict8 = pickle.load(f)


listDict = [loaded_dict1,loaded_dict2] #,loaded_dict3,loaded_dict4]
listDict2 = [loaded_dict5,loaded_dict6] #,loaded_dict7,loaded_dict8]

listDictAll = [loaded_dict1,loaded_dict2,loaded_dict3,loaded_dict4,loaded_dict5,loaded_dict6,loaded_dict7,loaded_dict8]

plot_results_cold(listDict, ".")
plot_results_mem(listDict2, ".")




































