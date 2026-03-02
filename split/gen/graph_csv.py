import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter
import csv
import matplotlib.ticker as ticker

with open("AzureFreq.csv", newline='') as csvfile:
    tb = csv.reader(csvfile, delimiter=',')
    row_list = list(tb)

row_list.pop(0)
total_small_requests = []
total_large_requests = []
minutes = []

for i in range(1440):
    total_small_requests.append(row_list[i][1])
    total_large_requests.append(row_list[i][2])
    minutes.append(row_list[i][0])

# Plot the results
fig, ax = plt.subplots()
plt.tight_layout()
fig.set_size_inches(120,90)
plt.grid()
#pols = ["LRU", "GD", "FREQ"]
#colors = ["tab:blue", "tab:green", "tab:red", "tab:orange", "midnightblue", "forestgreen", "firebrick", "goldenrod"]
colors = [["tab:blue", "midnightblue", "black", "lightblue"], ["tab:green", "forestgreen", "lightgreen", "darkgreen"], ["tab:orange", "goldenrod"], ["tab:red", "firebrick"], ["purple"], ["pink"]]
markers = ["o", "^", "p", "*", "D", "h"]
style = ["-", "-", "--", "--", ":", ":", "x", "x"]
patterns = [None, "//", None, None, None, None]
#labelList = [["Baseline LRU QoS","Modded LRU QoS"]]
xVals = []
yVals = []


 #   print(i)
xs = total_small_requests
ys = minutes

ax.plot(xs, ys, label="Small", linestyle=style[0], color=colors[0][0], marker=markers[0])
ax.grid(zorder=0)
xs = total_large_requests
ys = minutes

ax.plot(xs, ys, label="Large", linestyle=style[1], color=colors[1][1], marker=markers[1])
ax.grid(zorder=0)

ax.set_ylabel("Time")
ax.set_xlabel("Total Requests")
#ax.set_title(title)

#ax.legend(bbox_to_anchor=(1.32,.5), loc="right", columnspacing=1)
ax.legend(bbox_to_anchor=(1,.8), loc="right", columnspacing=1)

ax.xaxis.set_major_locator(ticker.MultipleLocator(base=300))

plt.rcParams.update({'font.size': 25})
#print(savePath)
plt.savefig("Azure.pdf", bbox_inches="tight", format="pdf")
#plt.savefig("myplot_cold.pdf")
plt.close(fig)