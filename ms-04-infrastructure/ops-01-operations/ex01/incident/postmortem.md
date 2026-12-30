# Deleting a single pod stops the service for 6 seconds

```text
outage start: 42 s
service restored: 48 s
unavailability: 6 s
failed requests: 8
```

The outage was caused on purpose on December 30, 2026, on a local Kubernetes cluster, to measure what it costs. Four clients send requests without a pause. The seconds are those of the capture, `restart.csv`. The 6 seconds stop when the failures end: the first answers came back 8 seconds after the deletion.

![Requests answered and failed per second around the outage](outage.svg)

## Timeline

- **0 to 41 s.** The service answers, without a single failure.
- **42 s.** The pod of the server is deleted. The 4 requests in flight are cut.
- **43 to 46 s.** No answer comes back. The 4 clients have sent a new request and are waiting.
- **47 s.** These 4 requests give up, after waiting for 5 seconds.
- **50 s.** The first answers come back. There is no other failure until the end of the capture.

## Cause

The server has a single replica. When its pod disappears, the Service has no pod left to send requests to. One deletion is enough to stop everything, whatever the reason for it.

The new pod was ready 2 seconds after the deletion. The clients waited until the end of their 5-second timeout before asking again. So the outage seen by the users is longer than the outage of the server.

## What protected the service

- The Deployment created a new pod within the same second, without anyone stepping in.
- The model was already on the volume, so the new pod did not have to download it.
- The readiness probe kept the pod out of the Service until the model was loaded.

## Alert

The objective is that 99% of the reads made by Prometheus succeed. The alert `ErrorBudgetBurn` fires when the remaining 1% is spent 14.4 times too fast, which means more than 14.4% of failed reads over 10 seconds. It fired 2 seconds after the deletion, with 2 reads missed out of 10, then stopped on its own.

The first command to run shows whether a new pod is ready:

```sh
kubectl -n inference get pods
```

The 10-second window makes such a short outage visible during the exercise. In production, it would wake someone up for an outage that is already over. A longer window would be needed, for example one hour.

## Fix

The first fix was tested. Neither is applied yet: the manifests still run one replica.

- **Run two replicas.** If one pod disappears, the other one keeps answering. The price is 1 Gi of memory and 2 CPUs reserved all the time. Prometheus must then read each pod, not only the Service.
- **Make the clients retry.** A second replica does not save the requests that the deleted pod was handling, but sending them again would. A timeout shorter than 5 seconds would notice the outage sooner, but it would also cut good answers, because some take more than 4 seconds on a normal day.

The same load was replayed twice with two replicas, deleting one of the two pods:

| | One replica | Two replicas, run 1 | Two replicas, run 2 |
|---|---|---|---|
| Requests lost to the deletion | 8 | 1 | 3 |
| Longest time without any answer, after the deletion | 7 s | 2 s | 1 s |
| Alert `ErrorBudgetBurn` | firing | silent | silent |

Two replicas reduce the loss, they do not remove it: the requests in flight on the deleted pod are still cut. The captures are [two-replicas-1.csv](two-replicas-1.csv) and [two-replicas-2.csv](two-replicas-2.csv).

## Limits

- **This is the third attempt.** The first capture ended 2 seconds after the deletion, too early to show the return.
- **Some requests fail without any outage.** Two failed about 30 seconds after the return in the second attempt, whose capture was not kept. Three failed before the deletion in the first run with two replicas. The probable cause is the 5-second timeout: in a separate measurement with no outage, answers took up to 4.7 seconds, so a small slowdown is enough to cross it. No such failure was caught in that measurement, so this is not proven.
- **One run on one laptop, with a small model.** A larger model takes longer to load, so its outage would probably last longer.
