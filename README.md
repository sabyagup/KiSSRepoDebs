# faascachemod
Research on reducing cold start in serverless platform

Relevant File Structure:
> \faascachemod
--> run_sim.sh #Single run of the simulator
--> multi_run.sh #Multiple runs of the simulator
--> run_sim_w_args.sh #Used by multi_run.sh
--> \split #contains various files called in a simulator run
-----> many_run.py #coordinates simulator runs across many memory pool sizes
-----> lamdaScheduler.py #used by many_run.py to run the simulation for a given memory pool size
-----> \gen #Contains files used for generating traces
--------> gen_huawei2023_trace.py #Generates a trace from Huawei 2023 data
--------> trace_split_functions.py #Prepares Azure data for trace generation
--------> gen_representative_trace.py #Generates a trace from Azure 2019 data
-----> \plotting #only used for interpreting results, new plotting code is elsewhere
--------> compute_policy_results.py #interprets the run data into an analyzed .pckl file
--> \GenData
-----> [trace].pckl #the pckl file for a generated trace is saved and used here
-----> pckl-percentile.py #prints various data about the size percentiles (useful for choosing small size cutoff)
-----> \shell
--------> [run].pckl #Many pckl files are saved here for each memory pool in the run, must be removed inbetween runs
-------->\pckl-archive\analyzed_archive #Saves analyzed run data here as well as graphing code
-------------> plot_multiple.py #plots multiple runs on the same graph. 
-------------> \plots #output of plot_multiple