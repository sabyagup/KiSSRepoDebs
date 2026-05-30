#!/usr/bin/python3
from collections import defaultdict
import numpy as np
import multiprocessing as mp
from multiprocessing import Pool, Value
import pickle
from collections import defaultdict
import os
from pprint import pprint
import csv
import pandas as pd

import matplotlib as mpl
mpl.rcParams.update({'font.size': 14})
mpl.use('Agg')
import matplotlib.pyplot as plt
import argparse
import pprint as pprint

def analyze_timings(policy, lambdas, msd):
    """ Effective access time, etc. """
    total_cold = []
    avg_latencies = [] 
    pct_increases  = []
    out_dict = dict()  #BAD: We'll insert some global and some per-key stats
    out_dict["global"] = dict()
    out_dict["global"]["server_cold"] = 0 
    total_accesses = 0 #for computing weighted averages 
    total_dropped = 0
    missesTotal = 0
    
    for k in sorted(msd.keys()):
        out_dict[k] = dict() 
        misses = msd[k]['misses']
        hits = msd[k]['hits']
        
        out_dict[k]["misses"] = misses 
        out_dict[k]["hits"] = hits 
        out_dict[k]["accesses"] = misses+hits
        out_dict[k]["dropped"] = msd[k]['dropped']
        #out_dict[k]["dropped_latency"] = msd[k]['dropped'] * lambdas[k][4]
        total_accesses += out_dict[k]["accesses"]
        total_dropped += msd[k]['dropped']
        missesTotal += msd[k]['misses']
        
        twarm = lambdas[k][3]
        trun = lambdas[k][2]
        
        out_dict[k]["total_cold"] = twarm*misses 
        
        out_dict["global"]["server_cold"] += out_dict[k]["total_cold"]        
        #Effective acccess time 
        out_dict[k]["eat"] = ((misses*trun) + (hits*(trun-twarm)))
        out_dict[k]["cold_eat"] = misses*trun
        out_dict[k]["eat_with_drop"] = ((msd[k]['dropped'] * (trun)) + (misses*trun) + (hits*(trun-twarm)))
        
        if trun-twarm == 0 or misses+hits == 0:
            pct_incr = 0
        else:
            pct_incr = (twarm*misses+(msd[k]['dropped'] * (trun)))/((misses+hits)*(trun-twarm))
        out_dict[k]["pct_incr_vs_all_hits"] = pct_incr
    #
    #print(out_dict)
    out_dict["global"]["server_cold"] = missesTotal/(total_accesses+0.00001) #0.00001 prevents division by zero in case all functions are dropped, returns cold start of zero in that case 
    
    out_dict["global"]["server_cold_total"] = missesTotal/(total_accesses + total_dropped + 0.000001)
    
    out_dict["global"]["wted_eat"] = sum([out_dict[k]["eat"]*(out_dict[k]["accesses"]+out_dict[k]["dropped"])/(total_accesses + total_dropped + 0.000001)
                                for k in msd.keys()])
     
    out_dict["global"]["wted_increase"] = sum([out_dict[k]["pct_incr_vs_all_hits"]*(out_dict[k]["accesses"]+out_dict[k]["dropped"])/(total_accesses + total_dropped + 0.000001)
                                for k in msd.keys()])
    
    out_dict["global"]["summed_eat"] = sum([out_dict[k]["eat"] 
                                for k in msd.keys()])
    out_dict["global"]["summed_cold"] = sum([out_dict[k]["cold_eat"] 
                                for k in msd.keys()])
    return out_dict

def analyze_QoS(policy, lambdas, msd):
    """ Effective access time, etc. """
    total_cold = []
    avg_latencies = [] 
    pct_increases  = []
    lambdaQoS_dict = dict()  #BAD: We'll insert some global and some per-key stats
    lambdaQoS_dict["global"] = dict()
    lambdaQoS_dict["global"]["server_cold"] = 0 
    QoS_accesses = 0 #for computing weighted averages 
    total_accesses = 0
    QoStotal_dropped = 0
    missesTotal = 0
    global overall_total_accesses
    #print("this is the first value for OVERALL "+str(overall_total_accesses))
    
    for k in sorted(msd.keys()):
        if lambdas[k][1] <= args.mem_large_size:
            #print("This should be smaller than 109: ")
            #print(lambdas[k][1])
            lambdask_sorted = []
            lambdask_sorted.append(k)
            lambdaQoS_dict[k] = dict() 
            misses = msd[k]['misses']
            hits = msd[k]['hits']
            missesTotal += msd[k]['misses']
            
            lambdaQoS_dict[k]["misses"] = misses 
            lambdaQoS_dict[k]["hits"] = hits 
            lambdaQoS_dict[k]["accesses"] = misses+hits
            lambdaQoS_dict[k]["dropped"] = msd[k]['dropped']
            #lambdaQoS_dict[k]["dropped_latency"] = msd[k]['dropped'] *  lambdas[k][4]
            QoS_accesses += lambdaQoS_dict[k]["accesses"]
            QoStotal_dropped += msd[k]['dropped']
            '''
            with overall_total_accesses.lock():
                overall_total_accesses += total_accesses
                print(overall_total_accesses.value)
            '''
            twarm = lambdas[k][3]
            trun = lambdas[k][2]
            
            lambdaQoS_dict[k]["total_cold"] = twarm*misses 
            
            lambdaQoS_dict["global"]["server_cold"] += lambdaQoS_dict[k]["total_cold"]        
            #Effective acccess time 
            lambdaQoS_dict[k]["eat"] = ((misses*trun) + (hits*(trun-twarm)))
            lambdaQoS_dict[k]["cold_eat"] = misses*trun
            lambdaQoS_dict[k]["eat_with_drop"] = ((msd[k]['dropped'] * (trun)) + (misses*trun) + (hits*(trun-twarm)))
            
            if trun-twarm == 0 or misses+hits == 0:
                pct_incr = 0
            else:
                pct_incr = twarm*misses/((misses+hits)*(trun-twarm))
            lambdaQoS_dict[k]["pct_incr_vs_all_hits"] = pct_incr
        #else:
            #print("pretty small")
        #
    '''
    print("regular QOS total accesses")
    print(total_accesses)
    print("QoS misses here")
    print(misses)
    '''
    #print(lambdaQoS_dict)
    lambdaQoS_dict["global"]["server_cold"] = missesTotal/(QoS_accesses+0.00001) #0.00001 prevents division by zero in case all functions are dropped, returns cold start of zero in that case 
    
    lambdaQoS_dict["global"]["server_cold_total"] = missesTotal/(QoS_accesses + QoStotal_dropped + 0.000001)
        
    lambdaQoS_dict["global"]["wted_eat"] = sum([lambdaQoS_dict[k]["eat"]*lambdaQoS_dict[k]["accesses"]/(QoS_accesses + QoStotal_dropped + 0.000001)
                                    for k in lambdask_sorted])
        
    lambdaQoS_dict["global"]["wted_increase"] = sum([lambdaQoS_dict[k]["pct_incr_vs_all_hits"]*lambdaQoS_dict[k]["accesses"]/(QoS_accesses + QoStotal_dropped + 0.000001)
                                    for k in lambdask_sorted])
                                    
    lambdaQoS_dict["global"]["summed_eat"] = sum([lambdaQoS_dict[k]["eat"] 
                                for k in lambdask_sorted])
    lambdaQoS_dict["global"]["summed_cold"] = sum([lambdaQoS_dict[k]["cold_eat"] 
                                for k in lambdask_sorted])
    #print("total access value "+str(total_accesses))
    return lambdaQoS_dict

def analyze_QoSlarge(policy, lambdas, msd):
    """ Effective access time, etc. """
    total_cold = []
    avg_latencies = [] 
    pct_increases  = []
    QoSlarge_dict = dict()  #BAD: We'll insert some global and some per-key stats
    QoSlarge_dict["global"] = dict()
    QoSlarge_dict["global"]["server_cold"] = 0 
    total_accesses = 0 #for computing weighted averages 
    total_dropped = 0
    missesTotal = 0
    #QoS = analyze_QoS()
    
    for k in sorted(msd.keys()):
        if lambdas[k][1] > args.mem_large_size:
            #if lambdas[k][1] < 109:
            #    return QoS(k)
            #print("THIS IS SUPPOSED TO BE BIGGER THAN 109: ")
            #print(lambdas[k][1])
            lambdask_sorted = []
            lambdask_sorted.append(k)
            QoSlarge_dict[k] = dict() 
            misses = msd[k]['misses']
            hits = msd[k]['hits']
            missesTotal += msd[k]['misses']
            
            QoSlarge_dict[k]["misses"] = misses 
            QoSlarge_dict[k]["hits"] = hits 
            QoSlarge_dict[k]["accesses"] = misses+hits 
            QoSlarge_dict[k]["dropped"] = msd[k]['dropped']
            #QoSlarge_dict[k]["dropped_latency"] = msd[k]['dropped'] * lambdas[k][4]
            total_accesses += QoSlarge_dict[k]["accesses"]
            total_dropped += msd[k]['dropped']
            
            twarm = lambdas[k][3]
            trun = lambdas[k][2]
            
            QoSlarge_dict[k]["total_cold"] = twarm*misses 
            
            QoSlarge_dict["global"]["server_cold"] += QoSlarge_dict[k]["total_cold"]        
            #Effective acccess time 
            QoSlarge_dict[k]["eat"] = ((misses*trun) + (hits*(trun-twarm)))
            QoSlarge_dict[k]["cold_eat"] = misses*trun
            QoSlarge_dict[k]["eat_with_drop"] = ((msd[k]['dropped'] * (trun)) + (misses*trun) + (hits*(trun-twarm)))
            
            if trun-twarm == 0 or misses+hits == 0:
                pct_incr = 0
            else:
                pct_incr = twarm*misses/((misses+hits)*(trun-twarm))
            QoSlarge_dict[k]["pct_incr_vs_all_hits"] = pct_incr
        #else:
            #print("not big enough")
        #
    QoSlarge_dict["global"]["server_cold"] = missesTotal/(total_accesses+0.000001) #0.00001 prevents division by zero in case all functions are dropped, returns cold start of zero in that case
    
    QoSlarge_dict["global"]["server_cold_total"] = missesTotal/(total_accesses + total_dropped + 0.000001)
        
    QoSlarge_dict["global"]["wted_eat"] = sum([QoSlarge_dict[k]["eat"]*QoSlarge_dict[k]["accesses"]/(total_accesses + total_dropped + 0.000001)
                                    for k in lambdask_sorted])
        
    QoSlarge_dict["global"]["wted_increase"] = sum([QoSlarge_dict[k]["pct_incr_vs_all_hits"]*QoSlarge_dict[k]["accesses"]/(total_accesses + total_dropped + 0.000001)
                                    for k in lambdask_sorted])
                                    
    QoSlarge_dict["global"]["summed_eat"] = sum([QoSlarge_dict[k]["eat"] 
                                for k in lambdask_sorted])
    QoSlarge_dict["global"]["summed_cold"] = sum([QoSlarge_dict[k]["cold_eat"] 
                                for k in lambdask_sorted])
    return QoSlarge_dict

def get_info_from_file(filename):
    try:
        policy, num_funcs, mem = filename[:-5].split("-")
    except:
        #print(filename[:-5])
        raise
    return policy, num_funcs, int(mem)

def load_data(path):
    with open(path, "r+b") as f:
        try:
            var = pickle.load(f)
            return var
        except:
            print(path)
            raise

def compute_timings(file):
    pth = os.path.join(data_path, file)
    policy, num_funcs, mem = get_info_from_file(file)
    #print("file loaded from: ")
    #print(file)
    policy, evdict, miss_stats, lambdas, capacity_misses, len_trace = load_data(pth)
    anal = analyze_timings(policy, lambdas, miss_stats)

    name = "{}-{}-{}.pckl".format(policy, num_funcs.replace("-", "_"), mem)
    save_pth = os.path.join(save_path, name)
    os.makedirs(save_path, exist_ok=True)
    # capacity_misses: dict[func_name] = invocations_not_handled
    # len_trace: long
    data = (policy, anal, capacity_misses, len_trace)
    with open(save_pth, "w+b") as f:
        pickle.dump(data, f)
    #print("compute policy results -- DONE: ", name)
    
    #dump to archive pckls
    archive_pth = os.path.join(args.analyzedArchive_dir, name)
    os.makedirs(args.analyzedArchive_dir, exist_ok=True)
    with open(archive_pth, "w+b") as f:
        pickle.dump(data, f)

def compute_QoS(file):
    pth = os.path.join(data_path, file)
    policy, num_funcs, mem = get_info_from_file(file)
    #print("file loaded from: ")
    #print(file)
    policy, evdict, miss_stats, lambdas, capacity_misses, len_trace = load_data(pth)
    QoS = analyze_QoS(policy, lambdas, miss_stats)
    name = "QoS{}-{}-{}.pckl".format(policy, num_funcs.replace("-", "_"), mem)
    save_pth = os.path.join(save_path, name)
    os.makedirs(save_path, exist_ok=True)
    # capacity_misses: dict[func_name] = invocations_not_handled
    # len_trace: long
    QoSdata = (policy, QoS, capacity_misses, len_trace)
    with open(save_pth, "w+b") as f:
        pickle.dump(QoSdata, f)
    #print("compute QoS -- DONE: ", name)
    
    #dump to archive pckls
    archive_pth = os.path.join(args.analyzedArchive_dir, name)
    os.makedirs(args.analyzedArchive_dir, exist_ok=True)
    with open(archive_pth, "w+b") as f:
        pickle.dump(QoSdata, f)

def compute_QoSlarge(file):
    pth = os.path.join(data_path, file)
    policy, num_funcs, mem = get_info_from_file(file)
    #print("file loaded from: ")
    #print(file)
    policy, evdict, miss_stats, lambdas, capacity_misses, len_trace = load_data(pth)
    #print(len_trace)
    QoSlarge = analyze_QoSlarge(policy, lambdas, miss_stats)
    name = "QoSLARGE{}-{}-{}.pckl".format(policy, num_funcs.replace("-", "_"), mem)
    save_pth = os.path.join(save_path, name)
    os.makedirs(save_path, exist_ok=True)
    # capacity_misses: dict[func_name] = invocations_not_handled
    # len_trace: long
    QoSLARGEdata = (policy, QoSlarge, capacity_misses, len_trace)
    with open(save_pth, "w+b") as f:
        pickle.dump(QoSLARGEdata, f)
            #writer = csv.writer(f)
            #for key, value in QoSlarge.items():
                    #writer.writerow([key, value])
            #writer.writerow(f)
    #print("compute QoS LARGE -- DONE: ", name)
    
    #dump to archive pckls
    archive_pth = os.path.join(args.analyzedArchive_dir, name)
    os.makedirs(args.analyzedArchive_dir, exist_ok=True)
    with open(archive_pth, "w+b") as f:
        pickle.dump(QoSLARGEdata, f)

def compute_all():
    with mp.Pool() as pool:
        #print(overall_total_accesses)
        files = [file for file in os.listdir(data_path) if os.path.isfile(os.path.join(data_path, file))]
        #print("computing {} files".format(len(files)))
        #pool.map(compute_splitter, files)

        #pool.map(compute_totalaccesses, files)

        #THIS IS THE ORIGINAL COMPUTE -- UNCOMMENT AFTER TESTING
        pool.map(compute_timings, files)


        #pool.map(compute_pctcold, files)

        #THESE ARE IMPORTANT
        pool.map(compute_QoS, files)
        pool.map(compute_QoSlarge, files)

def dump_to_csv(loaded_dict,csvname):
    totalMiss=0
    totalHits=0
    totalDrop=0
    totalAcc = 0
    totalExecT=0

    for i in loaded_dict[2].keys():
        totalMiss += loaded_dict[2][i]['misses']
        totalHits += loaded_dict[2][i]['hits']
        totalDrop += loaded_dict[2][i]['dropped']
        totalExecT += loaded_dict[3][i][2] * loaded_dict[2][i]['misses'] + loaded_dict[2][i]['hits'] * (loaded_dict[3][i][2] - loaded_dict[3][i][3])
    
    totalAcc = totalMiss+totalDrop+totalHits

    
    with open(csvname,'w') as csvfile:
        csvfile.write('MODDED')
        for i in loaded_dict[2].keys():
            csvfile.write(','+i)
        
        csvfile.write('\n')
        csvfile.write('misses')
        for i in loaded_dict[2].keys():
            csvfile.write(','+str(loaded_dict[2][i]['misses']))
    
        csvfile.write('\n')
        csvfile.write('hits')
        for i in loaded_dict[2].keys():
            csvfile.write(','+str(loaded_dict[2][i]['hits']))
    
        csvfile.write('\n')
        csvfile.write('dropped')
        for i in loaded_dict[2].keys():
            csvfile.write(','+str(loaded_dict[2][i]['dropped']))
    
        csvfile.write('\n')
        csvfile.write('total')
        for i in loaded_dict[2].keys():
            csvfile.write(','+str(loaded_dict[2][i]['misses']+loaded_dict[2][i]['hits']+loaded_dict[2][i]['dropped']))
    
        csvfile.write('\n')
        csvfile.write('\n') 
        csvfile.write('mem-size')
        for i in loaded_dict[2].keys():
            csvfile.write(','+str(loaded_dict[3][i][1]))
        
        csvfile.write('\n')
        csvfile.write('trun')
        for i in loaded_dict[2].keys():
            csvfile.write(','+str(loaded_dict[3][i][2]))
    
        csvfile.write('\n')
        csvfile.write('twarm')
        for i in loaded_dict[2].keys():
            csvfile.write(','+str(loaded_dict[3][i][3]))
    
        csvfile.write('\n')
        csvfile.write('\n')
        csvfile.write('Function Execution Time')
        for i in loaded_dict[2].keys():
            csvfile.write(','+str(loaded_dict[3][i][2] * loaded_dict[2][i]['misses'] + loaded_dict[2][i]['hits'] * (loaded_dict[3][i][2] - loaded_dict[3][i][3])))
    
        csvfile.write('\n')
        csvfile.write('\n')
        csvfile.write('Total Execution Time,' + str(totalExecT) + ',,' + '% of Hits (ignoring dropped),' + str(totalHits/(totalHits+totalMiss)*100) + '%')
        csvfile.write('\n')
        csvfile.write('Total Functions Run,' + str(totalMiss+totalHits) + ',,' + 'Average Runtime per Function,' + str(totalExecT/(totalHits+totalMiss)))
        csvfile.write('\n')
        csvfile.write('Total Functions Dropped,' + str(totalDrop) + ',,' + '% of Functions Dropped,' + str(totalDrop/totalAcc*100) + '%')

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='analyze FaasCache Simulation')
    parser.add_argument("--output_dir", type=str, required=False)
    parser.add_argument("--analyzed_dir", type=str, required=False)
    parser.add_argument("--csv_dir", type=str, required=False)
    parser.add_argument("--analyzedArchive_dir", type=str, required=False)
    parser.add_argument("--mem_large_size", type=float, required=False)
    args = parser.parse_args()
    data_path = args.output_dir
    save_path = args.analyzed_dir
    print("Beginning Simulator Results Analysis")
    for file in os.listdir(args.output_dir):
        if file.endswith(".pckl"):
            with open(os.path.join(args.output_dir, file), 'rb') as f:
                loaded_dict1 = pickle.load(f)
            print("Opening:", os.path.join(args.output_dir, file))
            fname = os.path.splitext(os.path.basename(os.path.abspath(file)))[0]
            csvPath = os.path.join(args.csv_dir, fname + '.csv')
            
            dump_to_csv(loaded_dict1,csvPath)
          
    compute_all()
    print("Finished Simulator Results Analysis")
    
    