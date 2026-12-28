"""Download the partial PEERS EDF files for the locked 230-participant sample."""
import os
import pandas as pd
from _config import DATA_DIR, PEERS_EVENTS
import _peers_partial_lib as P


def main():
    path = os.path.join(DATA_DIR, 'main230_list.tsv')
    rows = [line.split('\t')[:2] for line in open(path, encoding='utf-8').read().splitlines()[1:] if line.strip()]
    for sub, ses in rows:
        ev_path = os.path.join(PEERS_EVENTS, sub + '.tsv')
        if not os.path.exists(ev_path):
            raise FileNotFoundError('Run _peers_first_events_scan.py first; missing ' + ev_path)
        ev = pd.read_csv(ev_path, sep='\t', low_memory=False)
        P.download_partial(sub, ses, ev)


if __name__ == '__main__':
    main()