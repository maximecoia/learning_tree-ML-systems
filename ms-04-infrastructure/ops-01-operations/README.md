# Serving a language model on Kubernetes, and measuring what breaks

llama-server answers requests inside a local Kubernetes cluster, Prometheus
reads its metrics, and an outage is caused on purpose to measure its cost.
This is a personal project, built one exercise at a time. Each exercise is a
folder that runs on its own.

```text
clients ------> Service llama ------> pod llama-server ------> volume
                      ^               Qwen2.5 0.5B             the model file
                      |
Prometheus -----------+  reads /metrics and evaluates the alert
```

## The exercises

| Exercise | What it does | Evidence |
|---|---|---|
| [ex00](ex00) | Serves the model in the cluster and has Prometheus read it | [metrics.txt](ex00/evidence/metrics.txt), the metrics of the server, and [targets.json](ex00/evidence/targets.json), the target seen `up` by Prometheus |
| [ex01](ex01/README.md) | Deletes the only pod under load, fires an alert, and explains the outage | [the post-mortem](ex01/incident/postmortem.md) and [its raw capture](ex01/incident/restart.csv) |

## The main result

| | One replica | Two replicas, two runs |
|---|---|---|
| Requests lost when a pod is deleted | 8 | 1, then 3 |
| Alert on the error budget | firing | silent |

With one replica, the new pod was ready in about 2 seconds, but the clients
saw 6 seconds of outage: they were waiting for their own timeout. A second
replica reduces the loss without removing it, because the requests in flight on
the deleted pod are still cut. The [post-mortem](ex01/incident/postmortem.md)
gives the timeline, the cause and the limits of the measurement.

## Choices

| Choice | Reason |
|---|---|
| The model lives on a volume | A new pod does not download 469 MiB again |
| Three probes ask the server itself | No traffic arrives before the model is loaded, and a stuck server is restarted |
| Image versions and the model file are pinned | The same files give the same server later |
| CPU and memory have requests and limits | One pod cannot starve the machine |

## Try it

You need Docker, kind and kubectl. The first start downloads the images and the
model.

```sh
kind create cluster --name inference
kubectl apply -k ex00/k8s/inference
kubectl -n inference rollout status deploy/llama
kubectl -n inference port-forward svc/llama 8080:8080
```

In another terminal, ask a question:

```sh
curl -s localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"messages": [{"role": "user", "content": "Name three fruits."}], "max_tokens": 32}'
```

Remove the cluster:

```sh
kind delete cluster --name inference
```

To replay the outage, follow the [README of ex01](ex01/README.md#reproduce).
