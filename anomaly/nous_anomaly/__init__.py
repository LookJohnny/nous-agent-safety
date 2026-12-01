"""Anomaly detection on LLM internal activations: one feature pipeline, supervised heads and one-class detectors."""
import importlib.util, os, sys

if importlib.util.find_spec("nous_core") is None:
    _core = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "core"))
    if os.path.isdir(os.path.join(_core, "nous_core")) and _core not in sys.path:
        sys.path.insert(0, _core)

__version__ = "0.1.0"
