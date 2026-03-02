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
    fig.set_size_inches(10,3)
    pols = ["LRU", "GD", "FREQ"]
    colors = ["tab:blue", "tab:green", "tab:red", "tab:orange", "midnightblue", "forestgreen", "firebrick", "goldenrod"]
    #colors = [["tab:blue", "midnightblue", "black"], ["tab:green", "forestgreen", "lightgreen"]]
    markers = ["o", "^", "1", "p", "*", "+", "x", "D", "h"]
    style = ["-", "-", "--", "--", ":", ":"]
    #labelList = [["BaselineLRU", "80-20 SplitLRU", "75-25 SplitLRU", "90-10 SplitLRU"],["BaselineGD", "80-20 SplitGD", "75-25 SplitGD", "90-10 SplitGD"],["BaselineFREQ", "80-20 SplitFREQ", "75-25 SplitFREQ", "90-10 SplitFREQ"]]
    labelList = ["LRU Difference Graph (Baseline - MA)","GD Difference Graph (Baseline - MA)", "GD Difference Graph (Baseline - MA)", "FREQ Difference Graph (Baseline - MA)"]
    xVals = []
    yVals = []
    
    #for j, rdict in enumerate(dictList):
    for i, policy in enumerate(pols):
        #pprint(rdict)
        xDs = []
        yDs= []
        for j, rdict in enumerate(dictList):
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
            #ax.plot(xs[::2], ys[::2], label=labelList[i][j], linestyle=style[i*2%6], color=colors[j][i]) #, marker=markers[i]
            xDs.append(xs[::2])
            yDs.append(ys[::2])
        
        ax.bar(xDs[0], [x-y for x, y in zip(yDs[0], yDs[1])], 0.3, label=labelList[i], linestyle=style[j%3], color=colors[j%6]) #, marker=markers[i]
    
    ax.set_ylabel("Decrease in % Cold Starts")
    ax.set_xlabel("Memory (GB)")
    ax.set_title("Difference Graph for % Cold Starts vs Memory (GB) of Various Policies")
    
    ax.legend(bbox_to_anchor=(1.32,.5), loc="right", columnspacing=1)
    #ax.legend(bbox_to_anchor=(1,.6), loc="right", columnspacing=1)
    
    ax.xaxis.set_major_locator(ticker.MultipleLocator(base=1))
    
    savePath = os.path.join(save_path, "plots/ColdStarts" + efname)
    print(savePath)
    plt.savefig(savePath, bbox_inches="tight")
    #plt.savefig("myplot_cold.pdf")
    plt.close(fig)
    
def plot_results_mem(dictList, save_path):
    fig, ax = plt.subplots()
    plt.tight_layout()
    fig.set_size_inches(10,3)
    pols = ["LRU","GD","FREQ"]
    colors = ["tab:blue", "tab:green", "tab:red", "tab:orange", "midnightblue", "forestgreen", "firebrick", "goldenrod"]
    #colors = [["tab:blue", "midnightblue", "black"], ["tab:green", "forestgreen", "lightgreen"]]
    markers = ["o", "^", "1", "p", "*", "+", "x", "D", "h"]
    style = ["-", "-", "--", "--", ":", ":"]
    #labelList = [["BaselineLRU", "80-20 SplitLRU", "75-25 SplitLRU", "90-10 SplitLRU"],["BaselineGD", "80-20 SplitGD", "75-25 SplitGD", "85-25 SplitGD"],["BaselineFREQ", "80-20 SplitFREQ", "75-25 SplitFREQ", "85-25 SplitFREQ"]]
    labelList = ["LRU Difference Graph (Baseline - MA)","GD Difference Graph (Baseline - MA)", "GD Difference Graph (Baseline - MA)", "FREQ Difference Graph (Baseline - MA)"]
    xVals = []
    yVals = []
    
    for i, policy in enumerate(pols):
        #pprint(rdict)
        xDs = []
        yDs= []
        for j, rdict in enumerate(dictList):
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
            #ax.plot(xs[::4], ys[::4], label=labelList[i][j], linestyle=style[i*2], color=colors[j][i]) #, marker=markers[i]
            #ax.bar(xs[::2], ys[::2], 0.3, label=labelList[i][j], linestyle=style[j%3], color=colors[j%8]) #, marker=markers[i]
            xDs.append(xs[::2])
            yDs.append(ys[::2])
    ax.bar(xDs[0], [x-y for x, y in zip(yDs[0], yDs[1])], 0.3, label=labelList[i], linestyle=style[j%3], color=colors[j%6])
    
    ax.set_ylabel("% Decrease in Execution Time Over Baseline")
    ax.set_xlabel("Memory (GB)")
    ax.set_title("Difference Graph for % Increase in Execution Time vs Memory (GB) of Various Policies")

    ax.xaxis.set_major_locator(ticker.MultipleLocator(base=1))

    #ax.legend(bbox_to_anchor=(1.32,.5), loc="right", columnspacing=1)
    ax.legend(bbox_to_anchor=(1,.6), loc="right", columnspacing=1)
    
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



#plot_results_all(listDictAll, ".")

'''
def plot_results_all(dictList, save_path):
    fig, ax = plt.subplots()
    plt.tight_layout()
    fig.set_size_inches(15,3)
    pols = ["LRU"]
    colors = ["tab:blue", "tab:green", "tab:red", "tab:orange", "midnightblue", "forestgreen", "firebrick", "goldenrod"]
    markers = ["o", "^", "1", "p", "*", "+", "x", "D", "h"]
    style = ["-", "--", ":"]
    labelList = [["BaselineLRUColdStarts", "80-20 SplitLRUColdStarts", "75-25 SplitLRUColdStarts", "85-25 SplitLRUColdStarts","BaselineLRUMemUtil", "80-20 SplitLRUMemUtil", "75-25 SplitLRUMemUtil", "85-25 SplitLRUMemUtil"],["BaselineGDColdStarts", "80-20 SplitGDColdStarts", "75-25 SplitGDColdStarts", "85-25 SplitGDColdStarts","BaselineLRUMemUtil", "80-20 SplitGDMemUtil", "75-25 SplitGDMemUtil", "85-25 SplitGDMemUtil"],["BaselineFREQColdStarts", "80-20 SplitFREQColdStarts", "75-25 SplitFREQColdStarts", "85-25 SplitFREQColdStarts","BaselineFREQMemUtil", "80-20 SplitFREQMemUtil", "75-25 SplitFREQMemUtil", "85-25 SplitFREQMemUtil"]]
    xVals = []
    yVals = []
    
    for j, rdict in enumerate(dictList):
        #pprint(rdict)
        for i, policy in enumerate(pols):
            pts = sorted(rdict[policy], key=lambda x: x[0])
            xs = [x/1024+0.05*j for x,y in pts]
            if j>3:
                ys = [y*100*25 for x,y in pts]
            else:
                ys = [y*100 for x,y in pts]
            xVals.append(xs)
            yVals.append(ys)
            print(policy, colors[j%8])
            print(labelList[i][j])
            ax.plot(xs, ys, label=labelList[i][j], linestyle=style[j%3], color=colors[j%8]) #, marker=markers[i]
            #ax.bar(xs, ys, 0.1, label=labelList[i][j], linestyle=style[j%3], color=colors[j%8]) #, marker=markers[i]
    
    ax.set_ylabel("% Cold Starts and % Increase in Execution Time")
    ax.set_xlabel("Memory (GB)")
    ax.legend(bbox_to_anchor=(1.32,.5), loc="right", columnspacing=1)
    savePath = os.path.join(save_path, "plots/ColdStartsVsMemUtil" + efname)
    print(savePath)
    plt.savefig(savePath, bbox_inches="tight")
    #plt.savefig("myplot_cold.pdf")
    plt.close(fig)
'''


































