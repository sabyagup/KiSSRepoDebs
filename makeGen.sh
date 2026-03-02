name=BACKUP_$(date +"%h-%d__%y__%H*%M")_GenData
mv C:/Users/NewUser/research/faascachemod/GenData C:/research/faascachemod/${name}
mkdir C:/research/faascachemod/GenData
mkdir C:/research/faascachemod/GenData/100
mkdir C:/research/faascachemod/GenData/figs
mkdir C:/research/faascachemod/GenData/memTrace
mkdir C:/research/faascachemod/GenData/memTraceStore
mkdir C:/research/faascachemod/GenData/oneTrace
mkdir C:/research/faascachemod/GenData/rare
mkdir C:/research/faascachemod/GenData/rareL
mkdir C:/research/faascachemod/GenData/rareLStore
mkdir C:/research/faascachemod/GenData/rareStore
mkdir C:/research/faascachemod/GenData/shell
mkdir C:/research/faascachemod/GenData/trace
mkdir C:/research/faascachemod/GenData/traceStore
mkdir C:/research/faascachemod/GenData/verify-test
mkdir C:/research/faascachemod/GenData/shell/analyzed
mkdir C:/research/faascachemod/GenData/shell/logs
#mkdir C:/research/faascachemod/GenData/shell/polComp
mkdir C:/research/faascachemod/GenData/shell/memory
cp C:/research/faascachemod/GenData/392-b.pckl C:/research/faascachemod/GenData
#sed -i 's|faas/faascache-sim/code|faas/faascachemod|g' *.*