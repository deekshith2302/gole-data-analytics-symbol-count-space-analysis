import subprocess
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def _run_gole_function(function_name, value):
    script = f"""
    import {{
        toGole,
        golePairs,
        goleCount
    }} from "@gole-number-system/gole-core";

    const value = {json.dumps(str(value))};

    const functions = {{
        toGole,
        golePairs,
        goleCount
    }};

    console.log(JSON.stringify(functions["{function_name}"](value)));
    """

    result = subprocess.run(
        ["node", "--input-type=module", "-e", script],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        check=True
    )

    return json.loads(result.stdout)


def toGole(value):
    return _run_gole_function("toGole", value)


def golePairs(value):
    return _run_gole_function("golePairs", value)


def goleCount(value):
    return _run_gole_function("goleCount", value)


def fromGole(value):
    raise NotImplementedError(
        "Use the official fromGole() API with the Gole representation. "
        "Do not convert long tracking IDs through JavaScript Number."
    )