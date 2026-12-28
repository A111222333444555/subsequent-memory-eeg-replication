"""Portable paths for the public reproduction package.

Large downloaded/intermediate files live outside the package. Set
MEMORY_EEG_CACHE to choose where they are stored (default: ~/.cache/memory_eeg_stage2).
"""
import os
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
REPRO_ROOT = str(_ROOT)
DATA_DIR = str(_ROOT / "data")
CACHE_ROOT = os.path.abspath(os.environ.get("MEMORY_EEG_CACHE", os.path.join(os.path.expanduser("~"), ".cache", "memory_eeg_stage2")))
PEERS_EVENTS = os.path.join(CACHE_ROOT, "peers_events")
PEERS_PARTIAL = os.path.join(CACHE_ROOT, "peers_partial")
DS4706_EVENTS = os.path.join(CACHE_ROOT, "ds004706_readonly_events")
DS4706_PARTIAL = os.path.join(CACHE_ROOT, "ds004706_partial")