import pickle
from collections import defaultdict
import os
from LambdaData import *
import pandas as pd
import numpy as np

def graph(name):
    with open(name, 'rb') as f:
        loaded_dict1 = pickle.load(f)
    mems = []
    memax = 0
    memin = 1000
    for d, t in loaded_dict1[1]:
        mems.append(d.mem_size)
        if memax < d.mem_size:
            memax = d.mem_size
        if memin > d.mem_size:
            memin = d.mem_size
        
    a = np.array(mems)
    
    with open(name+".csv",'w') as csvfile:
        csvfile.write('Percentile,Size(MB)'+"\n")
        for i in range(1, 99, 1):
            csvfile.write(str(i)+','+str(np.percentile(a, i))+"\n")

def perc(name):
    with open(name, 'rb') as f:
        loaded_dict1 = pickle.load(f)
    '''
    df = pd.DataFrame(loaded_dict1[1])
    df.to_csv(r'csv.csv')
    '''
    
    mems = []
    memax = 0
    memin = 1000
    for d, t in loaded_dict1[1]:
        mems.append(d.mem_size)
        if memax < d.mem_size:
            memax = d.mem_size
        if memin > d.mem_size:
            memin = d.mem_size
        
    a = np.array(mems)
    p35 = np.percentile(a, 35)
    p45 = np.percentile(a, 45)
    p50 = np.percentile(a, 50)
    p55 = np.percentile(a, 55)
    p60 = np.percentile(a, 60)
    p65 = np.percentile(a, 65)
    p70 = np.percentile(a, 70)
    p75 = np.percentile(a, 75)
    p80 = np.percentile(a, 80)
    p85 = np.percentile(a, 85)
    p90 = np.percentile(a, 90)
    p95 = np.percentile(a, 95)
    p99 = np.percentile(a, 99.5)
    
    print("The max size is", memax)
    print("The min size is", memin)
    print("invocations is", len(a))
    
    print("The 35th Percentile is", p35)
    print("The 45th Percentile is", p45)
    #print("The 50th Percentile is", p50)
    print("The 55th Percentile is", p55)
    #print("The 60th Percentile is", p60)
    print("The 65th Percentile is", p65)
    #print("The 70th Percentile is", p70)
    print("The 75th Percentile is", p75)
    #print("The 80th Percentile is", p80)
    print("The 85th Percentile is", p85)
    #print("The 90th Percentile is", p90)
    print("The 95th Percentile is", p95)
    #print("The 99th Percentile is", p99)
    
    #for file in os.listdir("/home/ugrads/j/jacob.criscione/faascachemod/GenData/shell/analyzed/"):
     #   if file.endswith(".pckl"):
      #      fname = os.path.splitext(os.path.basename(os.path.abspath(file)))[0]
        
#perc('1000-a.pckl')
#perc('1000-b.pckl')
#perc('huawei2023_day0-1-2_SuperCtest.pckl')
perc('200-b.pckl')

#graph('1000-a.pckl')
'''
graph('1000-b.pckl')
graph('1000-c.pckl')
graph('400-a.pckl')
graph('400-b.pckl')
graph('400-c.pckl')
graph('400-d.pckl')
'''