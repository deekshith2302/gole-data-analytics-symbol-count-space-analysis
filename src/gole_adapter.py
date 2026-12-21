import subprocess
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

ALLOWED_FUNCTIONS = {
    "toGole",
    "golePairs",
    "goleCount",
    "fromGole"
}


def _run_gole_function(function_name, value):

    if function_name not in ALLOWED_FUNCTIONS:
        raise ValueError("Unsupported Gole function")

    script = f"""
    import {{
        toGole,
        golePairs,
        goleCount,
        fromGole
    }} from "@gole-number-system/gole-core";

    const value = {json.dumps(str(value))};

    const functions = {{
        toGole,
        golePairs,
        goleCount,
        fromGole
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

    # JavaScript Number cannot safely represent all long tracking IDs.
    if len(str(value).replace(" ", "")) > 15:
        raise ValueError(
            "Long tracking IDs should not be converted through "
            "JavaScript Number. Use golePairs() to preserve exact digits."
        )

    return _run_gole_function("fromGole", value)