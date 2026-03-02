import os
import pandas as pd
from multiprocessing import Pool
from LambdaData import *
import pickle
from math import ceil
import statistics
import csv
import random
import numpy as np

#Set directories and which day csvs we combine
save_dir = '/home/ugrads/j/jacob.criscione/faascachemod/GenData/'

datapath = '/home/ugrads/j/jacob.criscione/faascachemod/Huawei_2023_Private/'
requestsDir = "requests_minute/"
execDir = "function_delay_minute/"
coldDir = "platform_delay_minute/"
memLimDir = "memory_limit_minute/"
memUseDir = "memory_usage_minute/"
day1 = "day_011.csv"
day2 = "day_012.csv"
day3 = "day_013.csv"

    
lambdas = {} #Will contain memory size and runtimes for different functions
invocations = {} #Will contain the amount of invocations for each function
occurences = {} #The number of times a given function shows up atleast once

cutoffs = [0,9,27,45,63,81,100] #When making the representative trace, we take functions proportionally from within each of these ranges, weighted by frequency.
pools = [[],[],[],[],[],[]] #Seperates the functions into the pools based on the above cutoffs
numberOfFunctions = 55 #Divisible by 11
trace = [] #Representative trace that will be run through the simulator
superCommonReductions = {} #Each super common function is reduced by a certain amount (currently the mean invocations for that function)
superCommon = [] #Contains the super common functions, defined as being in the highest cutoff range in the cutoffs above

#Open all files for the three days we are looking at
with open(os.path.join(datapath, requestsDir, day1), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list_requests1 = list(tb)

with open(os.path.join(datapath, execDir, day1), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list_exec1 = list(tb)

with open(os.path.join(datapath, coldDir, day1), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list_cold1 = list(tb)
    
with open(os.path.join(datapath, memLimDir, day1), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list_memLim1 = list(tb)
    
with open(os.path.join(datapath, memUseDir, day1), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list_memUse1 = list(tb)
    
with open(os.path.join(datapath, requestsDir, day2), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list_requests2 = list(tb)

with open(os.path.join(datapath, execDir, day2), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list_exec2 = list(tb)

with open(os.path.join(datapath, coldDir, day2), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list_cold2 = list(tb)
    
with open(os.path.join(datapath, memLimDir, day2), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list_memLim2 = list(tb)
    
with open(os.path.join(datapath, memUseDir, day2), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list_memUse2 = list(tb)
    
    
with open(os.path.join(datapath, requestsDir, day3), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list_requests3 = list(tb)

with open(os.path.join(datapath, execDir, day3), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list_exec3 = list(tb)

with open(os.path.join(datapath, coldDir, day3), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list_cold3 = list(tb)
    
with open(os.path.join(datapath, memLimDir, day3), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list_memLim3 = list(tb)
    
with open(os.path.join(datapath, memUseDir, day3), newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list_memUse3 = list(tb)

#SuperCgraph =[]

invocationDict = {}
supC = [27,28,33,39,60,65,66,72,73,75,86,92,96,97,131,147,150,160,161,164,165]
#supC = []

for j in range(1,1441): #Across all 1440 minutes with the day
    invocationDict[j] = [0,0,0.000000000001,0.000000000001]
    for i in range(2,202): #Across all 200 functions contained in that day
        if row_list_exec1[j][i] != '' and row_list_cold1[j][i] != '': #Makes sure entry isn't empty
            if str(i-2) not in lambdas: #Add to lambda, invocations, and occurences dictionaries
                lambdas[str(i-2)] = [[],[],[]]
                invocations[str(i-2)] = 0
                occurences[str(i-2)] = 0
            lambdas[str(i-2)][1].append(float(row_list_cold1[j][i])+float(row_list_exec1[j][i])) #trun is the total runtime
            lambdas[str(i-2)][2].append(float(row_list_cold1[j][i]))
        if row_list_memLim1[j][i] != '' and row_list_memUse1[j][i] != '':
            if str(i-2) not in lambdas:
                lambdas[str(i-2)] = [[],[],[]]
                invocations[str(i-2)] = 0
                occurences[str(i-2)] = 0
            lambdas[str(i-2)][0].append(float(row_list_memUse1[j][i])*float(row_list_memLim1[j][i]))
        if row_list_requests1[j][i] != '':
            invocations[str(i-2)] += float(row_list_requests1[j][i])
            occurences[str(i-2)] += 1
            
            if i-2 not in supC and row_list_memLim1[j][i] != '' and row_list_memUse1[j][i] != '' and row_list_requests1[j][i] != '':
                if float(row_list_requests1[j][i]) > 100000:
                    print(i-2, row_list_requests1[j][i], float(row_list_memUse1[j][i])*float(row_list_memLim1[j][i]))
                if float(row_list_memUse1[j][i])*float(row_list_memLim1[j][i]) <= 780:
                    invocationDict[j][0] += float(row_list_requests1[j][i])
                    invocationDict[j][2] += 1
                else:
                    invocationDict[j][1] += float(row_list_requests1[j][i])
                    invocationDict[j][3] += 1
                
            #if i == 162:
            #    SuperCgraph.append([j, float(row_list_requests1[j][i])])

#with open('SuperCData.csv', 'w') as f:
#    csv_writer = csv.writer(f)
#    csv_writer.writerows(SuperCgraph)


for j in range(1,1441):
    invocationDict[j+1440] = [0,0,0.000000000001,0.000000000001]
    for i in range(2,202):
        if row_list_exec2[j][i] != '' and row_list_cold2[j][i] != '':
            if str(i-2) not in lambdas:
                lambdas[str(i-2)] = [[],[],[]]
                invocations[str(i-2)] = 0
                occurences[str(i-2)] = 0
            lambdas[str(i-2)][1].append(float(row_list_cold2[j][i])+float(row_list_exec2[j][i]))
            lambdas[str(i-2)][2].append(float(row_list_cold2[j][i]))
        if row_list_memLim2[j][i] != '' and row_list_memUse2[j][i] != '':
            if str(i-2) not in lambdas:
                lambdas[str(i-2)] = [[],[],[]]
                invocations[str(i-2)] = 0
                occurences[str(i-2)] = 0
            lambdas[str(i-2)][0].append(float(row_list_memUse2[j][i])*float(row_list_memLim2[j][i]))
        if row_list_requests2[j][i] != '':
            invocations[str(i-2)] += float(row_list_requests2[j][i])
            occurences[str(i-2)] += 1
            
            if i-2 not in supC and row_list_memLim2[j][i] != '' and row_list_memUse2[j][i] != '' and row_list_requests2[j][i] != '':
                if float(row_list_memUse2[j][i])*float(row_list_memLim2[j][i]) <= 780:
                    invocationDict[j+1440][0] += float(row_list_requests2[j][i])
                    invocationDict[j+1440][2] += 1
                else:
                    invocationDict[j+1440][1] += float(row_list_requests2[j][i])
                    invocationDict[j+1440][3] += 1
            
for j in range(1,1441):
    invocationDict[j+2880] = [0,0,0.000000000001,0.000000000001]
    for i in range(2,202):
        if row_list_exec3[j][i] != '' and row_list_cold3[j][i] != '':
            if str(i-2) not in lambdas:
                lambdas[str(i-2)] = [[],[],[]]
                invocations[str(i-2)] = 0
                occurences[str(i-2)] = 0
            lambdas[str(i-2)][1].append(float(row_list_cold3[j][i])+float(row_list_exec3[j][i]))
            lambdas[str(i-2)][2].append(float(row_list_cold3[j][i]))
        if row_list_memLim3[j][i] != '' and row_list_memUse3[j][i] != '':
            if str(i-2) not in lambdas:
                lambdas[str(i-2)] = [[],[],[]]
                invocations[str(i-2)] = 0
                occurences[str(i-2)] = 0
            lambdas[str(i-2)][0].append(float(row_list_memUse3[j][i])*float(row_list_memLim3[j][i]))
        if row_list_requests3[j][i] != '':
            invocations[str(i-2)] += float(row_list_requests3[j][i])
            occurences[str(i-2)] += 1
            
            if i-2 not in supC and row_list_memLim3[j][i] != '' and row_list_memUse3[j][i] != '' and row_list_requests3[j][i] != '' and row_list_requests3[j][i] != '':
                if float(row_list_memUse3[j][i])*float(row_list_memLim3[j][i]) <= 780:
                    invocationDict[j+2880][0] += float(row_list_requests3[j][i])
                    invocationDict[j+2880][2] += 1
                else:
                    invocationDict[j+2880][1] += float(row_list_requests3[j][i])
                    invocationDict[j+2880][3] += 1
            
invocationList = []
for i in lambdas.keys(): #Take the averages of the values we gathered for each individual function
    if lambdas[i][0] != [] and lambdas[i][1] != [] and lambdas[i][2] != []:
        invocationList.append(invocations[i])

for i in lambdas.keys(): #Take the averages of the values we gathered for each individual function
    if lambdas[i][0] != [] and lambdas[i][1] != [] and lambdas[i][2] != []:
        memAvg = statistics.fmean(lambdas[i][0])
        trunAvg = statistics.fmean(lambdas[i][1])
        twarmAvg = statistics.fmean(lambdas[i][2])
        lambdas[i] = (i, int(memAvg), trunAvg, twarmAvg, 1)
        #invocationList.append(invocations[i])
    
with open("HuaweiFreq.csv",'w') as csvfile:
    csvfile.write('Minute,Small Avg Invocations per Minute,Large Avg Invocations per Minute'+"\n")
    for j in invocationDict.keys():
        csvfile.write(str(j)+","+str(invocationDict[j][0])+","+str(invocationDict[j][1])+"\n")
    
for i in range(len(cutoffs)):
    cutoffs[i] = np.percentile(invocationList, cutoffs[i]) #Set the cutoffs at the invocation amount corresponding to the percentiles specified
for i in invocations.keys():
    if cutoffs[0] <= invocations[i] < cutoffs[1]:
        pools[0].append(i)
    if cutoffs[1] <= invocations[i] < cutoffs[2]:
        pools[1].append(i)
    if cutoffs[2] <= invocations[i] < cutoffs[3]:
        pools[2].append(i)
    if cutoffs[3] <= invocations[i] < cutoffs[4]:
        pools[3].append(i)
    if cutoffs[4] <= invocations[i] < cutoffs[5]:
        pools[4].append(i)
    if cutoffs[5] <= invocations[i] < cutoffs[6]:
        pools[5].append(i)
        superCommonReductions[i] = invocations[i]/occurences[i]
        superCommon.append(i)


chosen = []
for i in range(int(numberOfFunctions/11)): #Add the amount of functions specified to 6 different pools, creating a represntative pool of functions
        chosen.append(int(pools[0].pop(random.randint(0,len(pools[0])-1))))
        chosen.append(int(pools[1].pop(random.randint(0,len(pools[1])-1))))
        chosen.append(int(pools[2].pop(random.randint(0,len(pools[2])-1))))
        chosen.append(int(pools[3].pop(random.randint(0,len(pools[3])-1))))
        chosen.append(int(pools[4].pop(random.randint(0,len(pools[4])-1))))
        chosen.append(int(pools[1].pop(random.randint(0,len(pools[1])-1))))
        chosen.append(int(pools[2].pop(random.randint(0,len(pools[2])-1))))
        chosen.append(int(pools[3].pop(random.randint(0,len(pools[3])-1))))
        chosen.append(int(pools[4].pop(random.randint(0,len(pools[4])-1))))
        chosen.append(int(pools[5].pop(random.randint(0,len(pools[5])-1))))
        chosen.append(int(pools[5].pop(random.randint(0,len(pools[5])-1))))

reductionFactor = 300 #Value by how much to reduce the invocations by

for j in range(1,1441): #Add functions to the trace
    for i in chosen:
        if row_list_requests1[j][i+2] != '':
            if str(i) in superCommon: #If the function is in the super common pool, reduce it by the super common reduction
                trace.append((LambdaData(str(i),lambdas[str(i)][1], lambdas[str(i)][2], lambdas[str(i)][3]),float(row_list_requests1[j][1])))
                if int(int(int(row_list_requests1[j][i+2])-superCommonReductions[str(i)])/reductionFactor) > 1:
                    for k in range(1,int(int(int(row_list_requests1[j][i+2])-superCommonReductions[str(i)])/reductionFactor)):
                        trace.append((LambdaData(str(i),lambdas[str(i)][1], lambdas[str(i)][2], lambdas[str(i)][3]),float(int(row_list_requests1[j][1])+k*60/int(float(int(row_list_requests1[j][i+2])-superCommonReductions[str(i)])/reductionFactor))))
            else:
                trace.append((LambdaData(str(i),lambdas[str(i)][1], lambdas[str(i)][2], lambdas[str(i)][3]),float(row_list_requests1[j][1])))
                if int(int(row_list_requests1[j][i+2])/reductionFactor) > 1:
                    for k in range(1,int(int(row_list_requests1[j][i+2])/reductionFactor)):
                        trace.append((LambdaData(str(i),lambdas[str(i)][1], lambdas[str(i)][2], lambdas[str(i)][3]),float(int(row_list_requests1[j][1])+k*60/int(float(row_list_requests1[j][i+2])/reductionFactor))))
                        
for j in range(1,1441):
    for i in chosen:
        if row_list_requests2[j][i+2] != '':
            if str(i) in superCommon:
                trace.append((LambdaData(str(i),lambdas[str(i)][1], lambdas[str(i)][2], lambdas[str(i)][3]),float(row_list_requests2[j][1])))
                if int(int(int(row_list_requests2[j][i+2])-superCommonReductions[str(i)])/reductionFactor) > 1:
                    for k in range(1,int(int(int(row_list_requests2[j][i+2])-superCommonReductions[str(i)])/reductionFactor)):
                        trace.append((LambdaData(str(i),lambdas[str(i)][1], lambdas[str(i)][2], lambdas[str(i)][3]),float(int(int(row_list_requests2[j][1]))+k*60/int(float(int(row_list_requests2[j][i+2])-superCommonReductions[str(i)])/reductionFactor))))
            else:
                trace.append((LambdaData(str(i),lambdas[str(i)][1], lambdas[str(i)][2], lambdas[str(i)][3]),float(row_list_requests2[j][1])))
                if int(int(row_list_requests2[j][i+2])/reductionFactor) > 1:
                    for k in range(1,int(int(row_list_requests2[j][i+2])/reductionFactor)):
                        trace.append((LambdaData(str(i),lambdas[str(i)][1], lambdas[str(i)][2], lambdas[str(i)][3]),float(int(row_list_requests2[j][1])+k*60/int(float(row_list_requests2[j][i+2])/reductionFactor))))
                        
for j in range(1,1441):
    for i in chosen:
        if row_list_requests3[j][i+2] != '':
            if str(i) in superCommon:
                trace.append((LambdaData(str(i),lambdas[str(i)][1], lambdas[str(i)][2], lambdas[str(i)][3]),float(row_list_requests3[j][1])))
                if int(int(int(row_list_requests3[j][i+2])-superCommonReductions[str(i)])/reductionFactor) > 1:
                    for k in range(1,int(int(int(row_list_requests3[j][i+2])-superCommonReductions[str(i)])/reductionFactor)):
                        trace.append((LambdaData(str(i),lambdas[str(i)][1], lambdas[str(i)][2], lambdas[str(i)][3]),float(int(row_list_requests3[j][1])+k*60/int(float(int(row_list_requests3[j][i+2])-superCommonReductions[str(i)])/reductionFactor))))
            else:
                trace.append((LambdaData(str(i),lambdas[str(i)][1], lambdas[str(i)][2], lambdas[str(i)][3]),float(row_list_requests3[j][1])))
                if int(int(row_list_requests3[j][i+2])/reductionFactor) > 1:
                    for k in range(1,int(int(row_list_requests3[j][i+2])/reductionFactor)):
                        trace.append((LambdaData(str(i),lambdas[str(i)][1], lambdas[str(i)][2], lambdas[str(i)][3]),float(int(row_list_requests3[j][1])+k*60/int(float(row_list_requests3[j][i+2])/reductionFactor))))

print("Starting Sort")
out_trace = sorted(trace, key=lambda x: x[1])   
print("Finished Sort")
with open(os.path.join(save_dir, "huawei2023_day11-12-13_52U_300RF.pckl"), "w+b") as f:
    # format: (lambdas, trace) => 
    # lambdas:    dict[func_name] = (mem_size, cold_time, warm_time, drop_time(obselete))
    # trace = [LambdaData(func_name, mem, cold_time, warm_time), start_time]
    data = (lambdas, out_trace)
    pickle.dump(data, f)