"""Educational Rational Method rainfall runoff comparison; not a flood forecast."""
import argparse
import json
import math
import sys
from pathlib import Path

def number(zone, key, low=0, high=1_000_000):
    value=zone.get(key)
    if type(value) not in (int,float) or not math.isfinite(value) or not low <= value <= high:
        raise ValueError(f"{key} must be a finite number between {low} and {high}")
    return float(value)

def assess_zone(zone):
    """Compute idealized flow and residual capacity in cubic metres per second."""
    if not isinstance(zone,dict):
        raise ValueError("zone must be an object")
    name=zone.get("name")
    if not isinstance(name,str) or not name.strip():
        raise ValueError("zone must have a name")
    intensity=number(zone,"rainfall_mm_h",0,1000)
    area=number(zone,"area_hectares",0,10000)
    runoff=number(zone,"runoff_coefficient",0,1)
    drain=number(zone,"drain_capacity_m3_s",0,10000)
    blocked=number(zone,"blockage_fraction",0,1)
    peak=(runoff*intensity*area)/360
    effective=drain*(1-blocked)
    return {"name":name,"estimated_peak_m3_s":round(peak,6),
            "assumed_available_drainage_m3_s":round(effective,6),
            "estimated_excess_m3_s":round(max(0,peak-effective),6),
            "exceeds_assumed_capacity":peak>effective}

def compare(scenarios):
    if not isinstance(scenarios,list) or not scenarios:
        raise ValueError("input must be a nonempty array of scenarios")
    seen=set()
    output=[]
    for item in scenarios:
        result=assess_zone(item)
        if result["name"] in seen:
            raise ValueError("scenario names must be unique")
        seen.add(result["name"])
        output.append(result)
    return {"model":"educational Rational Method", "scenarios":output,
            "warning":"Not a flood forecast or drainage design; do not use for safety decisions."}

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenarios",type=Path)
    args=parser.parse_args(argv)
    try:
        if args.scenarios.stat().st_size > 1_000_000:
            raise ValueError("file exceeds 1 MB")
        report=compare(json.loads(args.scenarios.read_text(encoding="utf8")))
    except (OSError,ValueError,RecursionError) as exc:
        print(f"floodlens: {exc}",file=sys.stderr)
        return 1
    print(json.dumps(report,indent=2,ensure_ascii=False))
    return 0

if __name__=="__main__":
    sys.exit(main())
