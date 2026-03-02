#!/bin/bash
rm /home/ugrads/j/jacob.criscione/faascachemod/GenData/shell/pckl-archive/analyzed_archive/plots/Data/*
python3 getParquet.py --name "Demo-Azure-Baseline" --dir_name 'Demo-Azure-Baseline'
python3 getParquet.py --name "Demo-Azure-70_30" --dir_name "Demo-Azure-70_30"
python3 getParquet.py --name "Demo-Azure-80_20" --dir_name "Demo-Azure-80_20"
python3 getParquet.py --name "Demo-Azure-90_10" --dir_name "Demo-Azure-90_10"

python3 UploadGoogleServerData.py --name "Demo-Azure"

rm /home/ugrads/j/jacob.criscione/faascachemod/GenData/shell/pckl-archive/analyzed_archive/plots/Data/*
rm /home/ugrads/j/jacob.criscione/faascachemod/GenData/shell/pckl-archive/analyzed_archive/*.csv