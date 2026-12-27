"""Return earliest dependency stages, without claiming capacity or readiness."""
import argparse
import json
from graphlib import TopologicalSorter
from pathlib import Path


def distinct(items):
    if len(dict(items)) != len(items):
        raise ValueError("duplicate project")
    return dict(items)


def order(plan):
    if not isinstance(plan, dict) or not plan:
        raise ValueError("provide a nonempty project map")
    for key, deps in plan.items():
        if not isinstance(key, str) or not key.strip() or not isinstance(deps, list):
            raise ValueError("each project needs a name and a dependency list")
        for dep in deps:
            if not isinstance(dep, str) or dep not in plan:
                raise ValueError(f"unknown prerequisite for {key}: {dep}")
        if len(set(deps)) != len(deps):
            raise ValueError(f"duplicate prerequisite for {key}")
    sorter = TopologicalSorter(plan)
    sorter.prepare()
    stages = []
    while sorter.is_active():
        stage = sorted(sorter.get_ready())
        stages.append(stage)
        sorter.done(*stage)
    return stages


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    try:
        plan = json.loads(parser.parse_args().file.read_text(), object_pairs_hook=distinct)
        print(json.dumps(order(plan)))
    except (OSError, ValueError, RecursionError) as exc:
        parser.error(str(exc))
