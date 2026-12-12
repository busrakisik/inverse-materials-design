"""Crosswalk source-reported trial identities without reading numeric outcomes."""
import argparse
import json
from pathlib import Path, PurePosixPath
import re
from scripts.bhs_v1232_origin_inventory import inspect, SOURCE, SIZE, read_bounded

TRIALS = ("T3S1","T3S2","T3S3","T4S1","T4S2","T4S3","T5S3")
MODELS = ("T3SS","T4SS","T5SS")
ROOT = "Data/Processed test and simulation data/"
SERIES = ROOT + "time_history_data/"
COMPARISON = ROOT + "comparison_figures.m"
ROUTE = re.compile(r"\bwh\s*=\s*\{([^}]+)\}\s*;\s*name\s*=\s*'Specimen (T[345]S[123])'")
TOKEN = re.compile(r"'(T[345]S[123S]_(?:TEST_[LR]|SIM_S))'")


def crosswalk(inventory):
    paths = [f["path"] for f in inventory["files"]
             if f["extension"] in (".st",".dic")]
    if len(set(paths)) != len(paths):
        raise ValueError("Duplicate measurement path")
    allowed = {SERIES + f"{trial}_TEST_{side}.{ext}"
               for trial in TRIALS for side in "LR" for ext in ("st","dic")}
    allowed |= {SERIES + f"{model}_SIM_S.{ext}"
                for model in MODELS for ext in ("st","dic")}
    if set(paths) - allowed:
        raise ValueError("Unresolved measurement identity")
    scripts = [s for s in inventory["author_routing_cues"] if s["path"] == COMPARISON]
    if len(scripts) != 1:
        raise ValueError("Unique author comparison script required")
    routes = {}
    for cue in scripts[0]["cues"]:
        match = ROUTE.search(cue["text"])
        if not match:
            continue
        trial = match.group(2)
        tokens = TOKEN.findall(match.group(1))
        if trial in routes or len(tokens) != 3:
            raise ValueError("Ambiguous comparison route")
        expected = trial[:2] + "SS_SIM_S"
        if tokens[0] != expected or any(not x.startswith(trial+"_TEST_") for x in tokens[1:]):
            raise ValueError("Inconsistent author route")
        routes[trial] = {"model":tokens[0],"test_references":tokens[1:],
                         "source_line":cue["line"]}
    if set(routes) != set(TRIALS):
        raise ValueError("Unresolved trial crosswalk")
    results = []
    for trial in TRIALS:
        channels = {}
        for ext in ("st","dic"):
            channels[ext] = {side: SERIES+f"{trial}_TEST_{side}.{ext}" in paths
                             for side in "LR"}
        route = routes[trial]
        duplicate = len(set(route["test_references"])) < 2
        if any(SERIES+ref+".dic" not in paths for ref in route["test_references"]):
            raise ValueError("Comparison references absent optical file")
        results.append({"trial":trial,"source_reported_origin":"PHYSICAL_TEST",
                        "channels":channels,"comparison":route,
                        "duplicate_comparison_reference":duplicate,
                        "complete_bilateral_optical_files":all(channels["dic"].values()),
                        "independent_bilateral_measurement_verified":False})
    sims = [{"model":m,"origin":"SIMULATION",
             "channels":{e:SERIES+f"{m}_SIM_S.{e}" in paths for e in ("st","dic")}}
            for m in MODELS]
    return {"trial_count":len(results),"simulation_count":len(sims),
            "trials":results,"simulations":sims,
            "physical_st_file_count":sum(sum(t["channels"]["st"].values()) for t in results),
            "physical_dic_file_count":sum(sum(t["channels"]["dic"].values()) for t in results),
            "missing_optical_sides":[t["trial"]+":"+s for t in results for s,v in t["channels"]["dic"].items() if not v],
            "duplicate_reference_trials":[t["trial"] for t in results if t["duplicate_comparison_reference"]],
            "numeric_outcomes_inspected":False,"physical_mechanism_admitted":False,
            "historical_prechoice_access_verified":False}


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    result=crosswalk(inspect(read_bounded(SOURCE,SIZE)))
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
