#!/usr/bin/python3
from collections import defaultdict
import multiprocessing as mp
from TraceGen import *
from LambdaScheduler3pool import LambdaScheduler
import pickle
import argparse
import os
import shutil
import pprint as pprint

def load_trace(num_functions, trace_path):
    fname = "{}.pckl".format(num_functions)
    with open(os.path.join(trace_path, fname), "r+b") as f:
        print("Opening Trace:\t" + fname)
        return pickle.load(f)

def compare_pols(policy, trace, mem_capacity=32000, args=None):
    print("THIS VALUE NEEDS TO BE CHECKED -------------> ")
    print(mem_capacity)
    save_pth = args.output_dir
    log_dir = args.log_dir
    archPath = args.shellArchive_dir
    
    #print("Logs:")
    #print(args.log_dir)
    name = "{}-{}-{}.pckl".format(policy, (args.trace_name).replace("-", "_"), mem_capacity)
    copy_pth = os.path.join(archPath, name)
    save_pth = os.path.join(save_pth, name)
    
    #print("Saves:")
    #print(save_pth)
    
    if not os.path.exists(save_pth):
        #print("------------------------------")
        result_dict = dict()
        evdicts = dict()
        misses = dict()
        #print(result_dict)
        #print(evdicts)
        #print(misses)

        #mem_small_allocation = args.mem_small_alloc
        #mem_large_allocation = args.mem_LARGE_alloc
        
        #L = LambdaScheduler(policy, mem_capacity*(mem_small_allocation), num_functions, char, log_dir)
        L = LambdaScheduler(policy, mem_capacity*(args.mem_small_alloc), args.trace_name, log_dir, args.mem_large_size)
        Lbig = LambdaScheduler("BIG_C_"+policy, mem_capacity*(args.mem_LARGE_alloc), args.trace_name, log_dir, args.mem_large_size)
        Lsup = LambdaScheduler("SUPER_C_"+policy, mem_capacity*(args.SUPER_C_alloc), args.trace_name, log_dir, args.mem_large_size)
        lambdas, trace = load_trace(args.trace_name, args.trace_dir)
        
        #Set super common list of functions unless this is a baseline run
        if args.SUPER_C_alloc != 0:
            superClist = ['27', '28', '39', '60', '65', '66', '72', '73', '75', '86', '92', '94', '96', '97', '131', '147', '150', '160', '161', '164', '165']
        else:
            superClist = []
        
        for d, t in trace:
            L.runActivation(d, t, Lbig, L, Lsup, False, False, superClist)
            
        #Normal Lambda
        L.MemUsageHist.flush()
        L.PerformanceLog.flush()
        L.PureCacheHist.flush()

        L.MemUsageHist.close()
        L.PerformanceLog.close()
        L.PureCacheHist.close()
        
        #Big C Lambda
        Lbig.MemUsageHist.flush()
        Lbig.PerformanceLog.flush()
        Lbig.PureCacheHist.flush()
        
        Lbig.MemUsageHist.close()
        Lbig.PerformanceLog.close()
        Lbig.PureCacheHist.close()
        
        #SUPER C Lambda
        if args.SUPER_C_alloc != 0:
            Lsup.MemUsageHist.flush()
            Lsup.PerformanceLog.flush()
            Lsup.PureCacheHist.flush()
            
            Lsup.MemUsageHist.close()
            Lsup.PerformanceLog.close()
            Lsup.PureCacheHist.close()
        
        # policy = string
        # L.evdict:    dict[func_name] = eviction_count
        # L.miss_stats: dict of function names whos entries are  {"misses":count, "hits":count}
        # lambdas:    dict[func_name] = (mem_size, cold_time, warm_time)
        # capacity_misses: dict[func_name] = invocations_not_handled
        # len_trace: long

        data = (policy, L.evdict, L.miss_stats(), lambdas, L.capacity_misses, len(trace))
        ##print("called LITTLE data from runActivation!\n")
        #name = "{}-{}-{}-{}.pckl".format("little_C_"+policy, num_functions, mem_capacity, char)
        #with open(save_pth, "w+b") as f:
           #pickle.dump(data, f)
        #Big C dump
        BIGdata = ("BIG_C_"+policy, Lbig.evdict, Lbig.miss_stats(), lambdas, Lbig.capacity_misses, len(trace))
        ##print("called BIG data from runActivation....\n")
        #name = "{}-{}-{}-{}.pckl".format("BIG_C_"+policy, num_functions, mem_capacity, char)
        #save_pth = os.path.join(args.output_dir, name)
        #with open(save_pth, "w+b") as f:
            #pickle.dump(BIGdata, f)

        SUPERdata = ("SUPER_C_"+policy, Lbig.evdict, Lbig.miss_stats(), lambdas, Lbig.capacity_misses, len(trace))
        #def merge_evdict(small, big):
        #    return(small.update(big))
        def merge_evdict(small, big):
            for x, y in big.items():
                if (x in small):
                    small[x].update(big[x])
                else:
                    small[x] = (big[x])
            return small
        #def merge_miss_stats(small, big):
        #    return(small.update(big))
        def merge_miss_stats(small, big):
            for x, y in big.items():
                if (x in small):
                    small[x].update(big[x])
                else:
                    small[x] = (big[x])
            return small
        #def merge_capacity_misses(small, big):
        #    return(small.update(big))
        def merge_capacity_misses(small, big):
            for x, y in big.items():
                if (x in small):
                    small[x].update(big[x])
                else:
                    small[x] = (big[x])
            return small
        
        #print("merging evdict...\n")
        total_evdict = merge_evdict(L.evdict, Lbig.evdict)
        if args.SUPER_C_alloc != 0:
            total_evdict = merge_evdict(total_evdict, Lsup.evdict)
        #print(total_evdict)
        #print("merging miss_stats........\n")
        total_miss_stats = merge_miss_stats(L.miss_stats(), Lbig.miss_stats())
        if args.SUPER_C_alloc != 0:
            total_miss_stats = merge_miss_stats(total_miss_stats, Lsup.miss_stats())
        #print(total_miss_stats)
        #print("merging capacity misses.................\n")
        total_capacity_misses = merge_capacity_misses(L.capacity_misses, Lbig.capacity_misses)
        if args.SUPER_C_alloc != 0:
            total_capacity_misses = merge_capacity_misses(total_capacity_misses, Lsup.capacity_misses)
        #print(total_capacity_misses)
        #print("MERGING COMPLETE\n")

        total_data = (policy, total_evdict, total_miss_stats, lambdas, total_capacity_misses, len(trace))
        #final_name = "{}-{}-{}-{}.pckl".format(policy, num_functions, mem_capacity, char)
        #save_pth = os.path.join(args.output_dir, final_name)
        #print("dumping data to pickle.....\n")
        with open(save_pth, "w+b") as f:
            pickle.dump(total_data, f)
        shutil.copy(save_pth, copy_pth)

    print("many_runs -- DONE: ", name)

def run_multiple_expts(args):
    #policies = ["GD", "TTL", "LRU", "LND", "HIST", "FREQ", "SIZE"]
    policies = ["LRU"]#, "GD", "FREQ", "TTL"]
    #mems = [5000]
    mems = [i for i in range(args.mem_range_min, args.mem_range_max, args.memstep)]
    mems = set(mems)
    results = []
    print(len(policies) * len(mems))
    with mp.Pool() as pool:
        for policy in policies:
            for mem in mems:
                for trace in [args.trace_name]:
                
                    #print("beginning compare_pols run............\n")
                    result = pool.apply_async(compare_pols, [policy, trace, mem, args])
                    results.append(result)
                    #print(result)
                    #print("ENTERING GOD MODE LOOK AT THIS LINE\n")
        [result.wait() for result in results]
        for result in results:
            r = result.get(results)
            #print(r)
            #print("ENTERING GOD MODE LOOK AT THIS LINE\n")
        if r is not None:
                #print(r)
                #print("\nR is not none--------- AAAAAA")
            print("oh god\n")
            #else:
                #print("\nR is none---------\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Run FaasCache Simulation')
    parser.add_argument("--trace_dir", type=str, required=False)
    parser.add_argument("--trace_name", type=str, required=False)
    parser.add_argument("--output_dir", type=str, required=False)
    parser.add_argument("--log_dir", type=str, required=False)
    #above used to point to shell\\logs
    parser.add_argument("--mem_small_alloc", type=float, required=False)
    parser.add_argument("--mem_LARGE_alloc", type=float, required=False)
    parser.add_argument("--SUPER_C_alloc", type=float, required=False)
    parser.add_argument("--mem_large_size", type=int, required=False)
    parser.add_argument("--memstep", type=int, required=False)
    parser.add_argument("--shellArchive_dir", type=str, required=False)
    parser.add_argument("--mem_range_min", type=int, required=False)
    parser.add_argument("--mem_range_max", type=int, required=False)
    args = parser.parse_args()
    mem_small_allocation = args.mem_small_alloc
    mem_large_allocation = args.mem_LARGE_alloc
    if not os.path.exists(args.output_dir):
        os.makedirs(args.output_dir)
    if not os.path.exists(args.log_dir):
        os.makedirs(args.log_dir)
    print("Saves:")
    print(args.output_dir)
    print("Logs:")
    print(args.log_dir)
    print(args.shellArchive_dir)
    print(args)
    print("Beginning Simulator Runs")
    run_multiple_expts(args)
    print("Finished Simulator Runs")
    '''
    with open('392-b.pckl', 'rb') as f:
        loaded_dict1 = pickle.load(f)
    df = pd.DataFrame(loaded_dict1[0])
    df.to_csv(r'ExecTimes.csv')
    '''


