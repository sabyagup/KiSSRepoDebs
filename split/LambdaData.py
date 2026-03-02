class LambdaData:
    def __init__ (self, kind, mem_size, run_time, warm_time, drop_min, xor_id:int=0):
        self.kind = kind 
        self.mem_size = mem_size
        self.run_time = run_time 
        self.warm_time = warm_time
        self.drop_min = drop_min
        self.xor_id = self.getXOR()
        
    #def __init__(self, idx:int):
    #    self.kind = self.kinds[idx]
    #    self.mem_size = self.mem_sizes[idx]
    #    self.run_time = self.run_times[idx]
    #    self.warm_time = self.warm_times[idx]

        
    def __eq__(self, other):
        if isinstance(other, LambdaData):
            return self.kind == other.kind 
        
    def __repr__(self):
        return str((self.kind, self.mem_size))
        
    def __lt__(self, other):
        return getXOR(self) < getXOR(other)
        
    def __gt__(self, other):
        return getXOR(self) > getXOR(other)
        
    def getXOR(self):
        if(self.mem_size == None or self.run_time == None):
            return None
        else :
            return self.mem_size ^ (self.run_time - self.warm_time)