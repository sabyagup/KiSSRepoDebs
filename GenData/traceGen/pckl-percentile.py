import pickle
from collections import defaultdict
import os
from LambdaData import *
import pandas as pd
import numpy as np

def perc(fname):
    with open(fname, 'rb') as f:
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
        
    a = np.array(mems)
    p65 = np.percentile(a, 65)
    
    print("The 65th Percentile for", fname, "is", p65)
    return
    #for file in os.listdir("/home/ugrads/j/jacob.criscione/faascachemod/GenData/shell/analyzed/"):
     #   if file.endswith(".pckl"):
      #      fname = os.path.splitext(os.path.basename(os.path.abspath(file)))[0]
        
perc("1000-a.pckl")
perc("1000-b.pckl")        
perc("1000-c.pckl")
perc("1000-d.pckl")        
perc("1000-e.pckl")
perc("1000-f.pckl")        
perc("1000-g.pckl")
perc("1000-h.pckl")        
perc("1000-i.pckl")
perc("1000-j.pckl")        
perc("1000-k.pckl")
perc("1000-l.pckl")        
perc("1000-m.pckl")
perc("1000-n.pckl")        
perc("1000-o.pckl")
perc("1000-p.pckl")        
perc("1000-q.pckl")
perc("1000-r.pckl")        
perc("1000-s.pckl")
perc("1000-t.pckl")        
perc("1000-u.pckl")
perc("1000-v.pckl")        
perc("1000-w.pckl")
perc("1000-x.pckl")        
perc("1000-y.pckl")
perc("1000-z.pckl")
perc("FullTrace-day11.pckl")