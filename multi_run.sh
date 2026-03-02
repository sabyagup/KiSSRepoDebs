#!/bin/bash

#Args: Directory Name, trace name, small ratio, large ratio, size cutoff, size cutoff for graphing
#bash run_sim_w_args.sh '/huawei2023-day_11_12_13-55U-300RF-other-90_10' 'huawei2023_day11-12-13_55U_300RF' 0.9 0.1 482 482
#bash run_sim_w_args.sh '/huawei2023-day_11_12_13-55U-300RF-other-80_20' 'huawei2023_day11-12-13_55U_300RF' 0.8 0.2 482 482
#bash run_sim_w_args.sh '/huawei2023-day_11_12_13-55U-300RF-other-70_30' 'huawei2023_day11-12-13_55U_300RF' 0.7 0.3 482 482
#bash run_sim_w_args.sh '/huawei2023-day_11_12_13-55U-300RF-other-Baseline' 'huawei2023_day11-12-13_55U_300RF' 1.0 0.0 320000 482

#Args: Directory Name, trace name, small ratio, large ratio, size cutoff, size cutoff for graphing
bash run_sim_w_args.sh '/Demo-Azure-90_10' '200-b' 0.9 0.1 165 165
bash run_sim_w_args.sh '/Demo-Azure-80_20' '200-b' 0.8 0.2 165 165
bash run_sim_w_args.sh '/Demo-Azure-70_30' '200-b' 0.7 0.3 165 165
bash run_sim_w_args.sh '/Demo-Azure-Baseline' '200-b' 1.0 0.0 320000 165