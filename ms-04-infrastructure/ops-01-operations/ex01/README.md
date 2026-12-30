# An inference server on Kubernetes, and one measured outage

A small language model served by llama-server on a local Kubernetes cluster.
Prometheus reads it every second, and an alert watches its error budget.
The outage below was caused on purpose, to measure what it costs.

## What runs

| Object | Role |
|---|---|
| Deployment `llama` | llama-server with Qwen2.5 0.5B, image version pinned, one replica |
| PersistentVolumeClaim `models` | keeps the model when the pod is replaced |
| Service `llama` | a stable address in front of the pod |
| Deployment `prometheus` | reads the server and evaluates the alert |

## Incident

The only pod was deleted while four clients were sending requests.

| Measure | Value |
|---|---|
| Unavailable, seen by the clients | 6 s |
| Requests lost | 8 |
| New pod ready | about 2 s after the deletion |
| Alert `ErrorBudgetBurn` firing | about 2 s after the deletion |

The server came back faster than its clients noticed. They were still waiting
for an answer to their previous request, until their 5-second timeout.

![Requests answered and failed per second around the outage](incident/outage.svg)

With two replicas, deleting one pod cost 1 request in a first run and 3 in a
second, and the alert stayed silent. The manifests here still run one replica.

Cause, protections, fixes and limits are in the
[post-mortem](incident/postmortem.md). The raw data is in
[restart.csv](incident/restart.csv), one line per second, and
[alerts.json](incident/alerts.json) shows the alert firing.

## Reproduce

You need Docker, kind, kubectl and Python 3. Run everything from this folder.
The first start downloads the images and a 469 MiB model.

```sh
kind create cluster --name outage
kubectl apply -k k8s/inference
kubectl -n inference rollout status deploy/llama
```

Start the clients. They run for 110 seconds. The first time, the cluster
downloads the Python image, so the command may wait up to 10 minutes:

```sh
kubectl -n inference run client --image=python:3.12-slim --restart=Never \
  --pod-running-timeout=10m --rm -i --quiet \
  -- python - 110 < incident/client.py > capture.csv
```

In another terminal, follow the capture. It gains one line per second:

```sh
tail -f capture.csv
```

When line 35 appears, press Ctrl+C and delete the pod:

```sh
kubectl -n inference delete pod -l app=llama
```

When the clients are done, compute the four figures:

```sh
python3 incident/read.py capture.csv
```

Remove the cluster:

```sh
kind delete cluster --name outage
```
