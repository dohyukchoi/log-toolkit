import re
from dataclasses import dataclass

FAILED_SSH = re.compile(
    r"sshd\[\d+\]: Failed password for (?:invalid user )?(?P<user>\S+) "
    r"from (?P<ip>[\d.]+) port (?P<port>\d+)"
)

@dataclass
class LogEvent:
    timestamp: str
    source: str      # "auth" or "web"
    event: str       # e.g. "ssh_failed"
    ip: str
    user: str | None = None

def parse_auth(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:                       # one line at a time (generator)
            m = FAILED_SSH.search(line)
            if m:
                yield LogEvent(line[:15], "auth", "ssh_failed",
                               m["ip"], m["user"])

if __name__ == "__main__":
    # quick manual test; doesn't run when the analyser imports this file
    for event in parse_auth("samples/auth.log"):
        print(event)