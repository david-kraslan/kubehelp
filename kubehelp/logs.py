# packages
import re
from typing import List, Dict

def preprocess_logs(logs: str) -> str:
    """
    dedup, filter, and group logs.
    
    - keeps ERROR/WARN lines if present
    - falls back to all non-empty lines if no ERROR/WARN are found
    - collapses repeated lines
    """
    lines = logs.splitlines()
    seen = {}

    for line in lines:
        if re.search(r"(ERROR|WARN)", line, re.IGNORECASE):
            key = line.strip()
            seen[key] = seen.get(key, 0) + 1

    if not seen:
        for line in lines:
            line = line.strip()
            if line:
                seen[line] = seen.get(line, 0) + 1

    processed = []
    for line, count in seen.items():
        suffix = f" (x{count})" if count > 1 else ""
        processed.append(line + suffix)

    return "\n".join(processed)


def chunk_logs(logs: str, max_lines: int = 500) -> List[str]:

    # split logs into chunks

    lines = logs.splitlines()
    chunks = []
    for i in range(0, len(lines), max_lines):
        chunk = "\n".join(lines[i:i + max_lines])
        chunks.append(chunk)
    return chunks


def extract_resources(logs: str) -> Dict[str, List[str]]:

    #extract common Kubernetes resource names and database names from logs

    resources = {
        "pods": set(),
        "services": set(),
        "databases": set(),
        "images": set()
    }

    # pod names
    pod_pattern = re.compile(r"\b[a-z0-9-]+-[a-z0-9]{5,10}\b")
    resources["pods"].update(pod_pattern.findall(logs))

    # database names (dbname/DB_NAME)
    db_pattern = re.compile(r"(?:dbname|DB_NAME)=([a-zA-Z0-9_-]+)")
    resources["databases"].update(db_pattern.findall(logs))

    # services (DNS format)
    svc_pattern = re.compile(r"\b[a-z0-9-]+\.svc\b")
    resources["services"].update(svc_pattern.findall(logs))

    # images (repo/name:tag)
    image_pattern = re.compile(r"[\w./-]+:[\w.-]+")
    resources["images"].update(image_pattern.findall(logs))

    return {k: list(v) for k, v in resources.items() if v}
