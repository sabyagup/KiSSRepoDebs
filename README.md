# Artifact: Paper ID 22: Reducing Cold Starts in Serverless Platforms

## Overview

This repository contains the artifact for our DEBS 2026 submission on reducing cold start overhead in serverless platforms using simulation-based evaluation.

The artifact includes:
- A configurable serverless cache simulator  
- Support for trace-driven evaluation using real-world workloads (Huawei, Azure)  
- Scripts to reproduce cold start and execution overhead results  

---

## Quick Start (Required for Artifact Evaluation)

After downloading and extracting the artifact:

```bash
cd KiSSRepoDebs
bash setup.sh
bash run.sh --quick
````

### What this does

* Sets up the Python environment
* Generates the required trace (if missing)
* Runs the simulator
* Processes results into structured outputs

### Expected Runtime

Less than 5–10 minutes on a standard machine.

***

## Expected Output

After execution:

* Simulation progress is printed to the console
* Output files are created in:
  * `GenData/shell/`
  * `GenData/shell/analyzed/`
* CSV summaries are generated under:
  * `GenData/analyzedCsvArchive/`

Execution should complete without errors.

***

## System Requirements

Tested on:

* Ubuntu 22.04 (or compatible Linux environment)
* Python 3.10+

Recommended:

* ≥ 8 GB RAM
* Multi-core CPU

***

## Repository Structure

```
.
├── run.sh                  # Main entry point
├── setup.sh               # Environment setup
├── run_sim.sh             # Core simulation script
├── run_sim_w_args.sh      # Parameterized simulation
├── multi_run.sh           # Batch execution (advanced)

├── split/
│   ├── many_run.py        # Main simulator driver
│   ├── lamdaScheduler.py
│   ├── gen/               # Trace generation
│   └── plotting/          # Result processing

├── GenData/
│   ├── *.pckl             # Trace files
│   ├── shell/             # Simulation outputs
│   ├── analyzed/          # Processed outputs
│   └── analyzedCsvArchive/  # Precomputed results
```

***

## Execution Pipeline

```
Trace → Simulation → Analysis → Output (CSV / pckl)
```

Steps:

1. Trace generation
2. Simulation (`many_run.py`)
3. Result processing (`compute_policy_results.py`)
4. Optional plotting

***

## Simulation Configuration

The simulator evaluates system behavior under different memory configurations and function classifications.

### Memory Range

Memory configurations are controlled in:

```
run_sim.sh
```

Key parameters:

```bash
mem_range_min=4000
mem_range_max=5000
memstep=4000
```

* `mem_range_min`: lowest memory value
* `mem_range_max`: highest memory value
* `memstep`: increment between runs

Example above evaluates a single configuration at 4000 units.

To explore a broader range:

```bash
mem_range_min=4000
mem_range_max=20000
memstep=2000
```

***

### Memory Allocation Split

Memory is divided between small and large functions:

```bash
mem_small_alloc=0.8
mem_LARGE_alloc=0.2
```

* 80% allocated to small functions
* 20% allocated to large functions

These values can be modified to evaluate different caching strategies.

***

### Large Function Threshold

The cutoff between small and large functions is defined by:

```bash
mem_large_size=569
```

* Functions with memory ≤ 569 → small
* Functions with memory > 569 → large

This threshold can be adjusted depending on workload characteristics.

***

## Trace Generation

The simulator requires:

```
GenData/huawei2023.pckl
```

This is automatically created by `run.sh` if not present.

To generate it manually:

```bash
python3 split/gen/gen_huawei2023_trace.py
```

***

## Output Description

After execution:

### `GenData/shell/`

* Raw simulation outputs (`.pckl`)

### `GenData/shell/analyzed/`

* Processed simulation results

### `GenData/analyzedCsvArchive/`

* CSV summaries of results

***

## Metrics Produced

The simulator computes:

* Cold start rate
* Cache behavior
* Execution time overhead
* QoS metrics for different function categories

***

## Cache Policies

Default policy:

```
LRU
```

Other policies (e.g., FREQ, GD) are supported.

To modify policies, edit:

```
split/many_run.py
```

***

## Plotting 

Plotting is **not required for artifact evaluation**.

The artifact is considered valid if the simulator runs successfully and produces output data as described in the Quick Start section.

However, plotting scripts are provided for additional analysis and visualization.


To generate plots manually:

```bash
python3 split/plotting/plot_run_across_mem.py
python3 split/plotting/plot_cold_across_mem.py
```

These scripts produce:

* Execution overhead vs memory
* Cold start rate vs memory

***

## Advanced Plotting

The script:

```
plot_multiple.py
```

generates multi-run comparisons and paper-quality figures.

This requires multiple experiment runs and is not necessary for artifact validation.

***

## Precomputed Results

The directory:

```
GenData/analyzedCsvArchive/
```

contains precomputed experimental results across various configurations.

These are included for reference but are not required for artifact execution.

***

## Supported Workloads

### Huawei

* Generated using included scripts

### Azure

* Provided as `.pckl` traces
* Used in extended experiments

***

## Reproducibility Notes

* All paths are relative
* No manual configuration is required
* Trace generation is automated
* The artifact runs directly after setup

***

## Troubleshooting

### Missing Trace File

Error:

```
FileNotFoundError: GenData/huawei2023.pckl
```

Fix:

```bash
python3 split/gen/gen_huawei2023_trace.py
```

***

### Path Issues

Some parts of the original code base used absolute paths (e.g., `/home/.../faascachemod/`).  
These have been replaced with relative paths. Please do the same if issue persits for runs outside of run.sh

If issues occur:

```bash
mkdir -p GenData/shell
mkdir -p GenData/shell/analyzed
mkdir -p GenData/shell/logs
```

***

### Virtual Environment Issues

```bash
rm -rf venv
bash setup.sh
```

***

### Permission Issues

```bash
chmod +x *.sh
```

***

### Running on Windows

It is recommended to run the artifact using:

* WSL (Windows Subsystem for Linux), or
* A native Linux environment

Running `.sh` scripts directly in PowerShell may cause issues.

***

## Notes for Artifact Evaluators

* Only the Quick Start section is required
* No manual configuration is necessary
* Plotting is optional
* Precomputed results are not required for evaluation

***

## Summary

This artifact provides:

* Reproducible simulation of serverless caching behavior
* Trace-driven evaluation using real workloads
* Quantitative analysis of cold start reduction


## Appendix
Relevant File Structure and Legends:
> \KiSSRepoDEBS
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