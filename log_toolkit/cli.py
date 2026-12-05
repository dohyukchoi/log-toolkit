import argparse
from log_toolkit.parser import parse_auth
from log_toolkit.analyser import detect_brute_force

def main() -> None:
    ap = argparse.ArgumentParser(prog="log_toolkit", description="Parse and analyse logs")
    ap.add_argument("logfile", help="path to the log file")
    ap.add_argument("--type", choices=["auth", "web"], default="auth")
    args = ap.parse_args()

    events = parse_auth(args.logfile)
    for finding in detect_brute_force(events):
        print(finding)