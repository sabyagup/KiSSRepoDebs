import pickle
from collections import defaultdict
import os
from LambdaData import *
import pandas as pd



#with open('LRU-1000_a-4000.pckl', 'rb') as f:
#    loaded_dict1 = pickle.load(f)
with open('huawei2023_day0-1-2_52U_300RF.pckl', 'rb') as f:
    loaded_dict2 = pickle.load(f)

#df = pd.DataFrame(loaded_dict1[3])
#df.to_csv(r'csv.csv')
#df = pd.DataFrame(loaded_dict2[1])
#df.to_csv(r'csv2.csv')

#for file in os.listdir("/home/ugrads/j/jacob.criscione/faascachemod/GenData/shell/analyzed/"):
 #   if file.endswith(".pckl"):
  #      fname = os.path.splitext(os.path.basename(os.path.abspath(file)))[0]
invocs = {}  
  
for i in range(200):
    invocs[str(i)] = 0
for i in range(1, len(loaded_dict2[1][1])):
    print(loaded_dict2[1][0][i])
    invocs[str(loaded_dict2[1][0][i].kind)] += 1
    
    
df = pd.DataFrame(invocs)
df.to_csv(r'csv2.csv')