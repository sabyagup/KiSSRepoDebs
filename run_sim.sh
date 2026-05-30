#!/bin/bash
set -e

# Get repo root dynamically
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BASE_DIR="$SCRIPT_DIR"


#Marks what version of the run is being done, automatically makes an archive of the data, performs three runs then graphs them against eachother
version_dir1="/huawei2023-day11-55th"

#The rest of the directories should only need changed for the initial setup of the simulator
home_dir="$BASE_DIR"
trace_dir="$home_dir/GenData"
output_dir="/home/ugrads/j/jacob.criscione/faascachemod/GenData/shell"
log_dir="$output_dir/logs"
memory_dir="$output_dir/memory"
analyzed_dir="$output_dir/analyzed"
plot_dir1="$home_dir/GenData/figs/newplots$version_dir1"
plot_dir2="$home_dir/GenData/figs/newplots$version_dir2"
plot_dir3="$home_dir/GenData/figs/newplots$version_dir3"

#Archival Directories
csv_dir1="$home_dir/GenData/analyzedCsvArchive$version_dir1" #Contains CSVs of the raw preformance data
shellArchive_dir1="$output_dir/pckl-archive$version_dir1"    #Archives the shell pckls so they don't need regenerated every time you want to graph them
analyzedArchive_dir1="$output_dir/pckl-archive/analyzed_archive$version_dir1" #Archives the analyzed shell pckls for use in graphing

#Creates Directories For the Version of the Run
mkdir -p "$shellArchive_dir1"
mkdir -p "$csv_dir1"
mkdir -p "$analyzedArchive_dir1"

#filename of the trace pckl being used, without .pckl extension
trace_name="huawei2023"

#memory split ratios for small C and big C, respectively, use small = 1.0 and large = 0.0 for baseline runs, both numbers should add up to 1.0
mem_small_allocation1=0.8
mem_LARGE_allocation1=0.2

#Define what size a "big" function is. Baseline runs use an absurdly large value (>10,000) to prevent the sim from ever splitting the cache
mem_large_size1=569

#Define what size a "big" function is for purposes of graphing, should match above value unless doing a baseline run.
mem_large_sizeG=569

#memory range and step for memory pool sizes
memstep=4000
mempoolmin=4000
mempoolmax=5000

#Cleanup Shell Pickles
rm -f "$output_dir"/*.pckl
rm -f "$log_dir"/*

# run simulation
python3 ./split/many_run.py --trace_dir $trace_dir --trace_name $trace_name --output_dir $output_dir --log_dir $log_dir --memstep $memstep --shellArchive_dir $shellArchive_dir1 --mem_small_alloc $mem_small_allocation1 --mem_LARGE_alloc $mem_LARGE_allocation1 --mem_large_size $mem_large_size1 --mem_range_min $mempoolmin --mem_range_max $mempoolmax

#Interpret Results
python3 ./split/plotting/compute_policy_results.py --output_dir $output_dir --analyzed_dir $analyzed_dir --csv_dir $csv_dir1 --analyzedArchive_dir $analyzedArchive_dir1 --mem_large_size $mem_large_sizeG

# plot graphs

# python3 ./split/plotting/plot_many.py
