"""Send requests without a pause and count, second by second, what comes back.

Runs inside the cluster, so it calls the Service like a real client would.
Usage: python client.py SECONDS > restart.csv
"""
import json
import sys
import threading
import time
import urllib.request

URL = "http://llama.inference.svc.cluster.local:8080/v1/chat/completions"
BODY = json.dumps({
    "messages": [{"role": "user", "content": "Name three fruits."}],
    "max_tokens": 16,
}).encode()
HEADERS = {"Content-Type": "application/json"}

ok: dict[int, int] = {}
failed: dict[int, int] = {}
lock = threading.Lock()
start = time.time()


def worker() -> None:
    """One client: ask, wait for the answer, note the result, start again."""
    while True:
        try:
            request = urllib.request.Request(URL, BODY, HEADERS)
            urllib.request.urlopen(request, timeout=5).read()
            table = ok
        except Exception:
            table = failed
        second = int(time.time() - start)
        with lock:
            table[second] = table.get(second, 0) + 1
        time.sleep(0.25)


for _ in range(4):
    threading.Thread(target=worker, daemon=True).start()

print("t_s,succeeded,failed", flush=True)
for second in range(int(sys.argv[1])):
    # Wait until this second is over before writing its line.
    time.sleep(max(0, start + second + 1 - time.time()))
    with lock:
        line = f"{second},{ok.get(second, 0)},{failed.get(second, 0)}"
    print(line, flush=True)
