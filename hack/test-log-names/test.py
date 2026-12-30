"""The fake pods, the fake Kubernetes API and the checks of run.sh."""
import json, os, shutil, sys, time, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

NODE = os.environ["NODE"]
LONG = "customer-payments-reconciliation-service-production-eu"
LABELS = {"k8s.namespace.name", "k8s.pod.name", "k8s.container.name", "service.name"}
NOW = int(os.environ["NOW"])


def generated(base):
    """A pod name as Kubernetes generates it: cut to 58 characters plus 5 random ones."""
    return base[:58] + "x7kqz"


def pod(name, kind=None, owner=None, **labels):
    meta = {"name": name, "namespace": "ns", "uid": name, "resourceVersion": "1", "labels": labels,
            "creationTimestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(NOW))}
    if kind:
        meta["ownerReferences"] = [{"apiVersion": "v1", "kind": kind, "name": owner, "uid": owner, "controller": True}]
    return {"metadata": meta, "spec": {"nodeName": NODE, "containers": [{"name": "app", "image": "app:1"}]},
            "status": {"phase": "Running"}}


def deployment(name):
    return pod(generated(f"{name}-7d9f8b6c54-"), "ReplicaSet", f"{name}-7d9f8b6c54", **{"pod-template-hash": "7d9f8b6c54"})


def rollout(name):
    return pod(generated(f"{name}-7d9f8b6c54-"), "ReplicaSet", f"{name}-7d9f8b6c54",
               **{"rollouts-pod-template-hash": "7d9f8b6c54"})


def job(name, **labels):
    return pod(generated(f"{name}-"), "Job", name, **labels)


# (what, pod, name with the API, name without it; None = don't check, the guess is wrong for long names)
CASES = [
    ("Deployment", deployment("web"), "web", "web"),
    ("Deployment, long", deployment(LONG), LONG, None),
    ("Deployment ending in a number", deployment("shop-2"), "shop-2", "shop-2"),
    ("StatefulSet", pod("db-0", "StatefulSet", "db"), "db", "db"),
    ("StatefulSet, long", pod(f"{LONG}-0", "StatefulSet", LONG), LONG, LONG),
    ("DaemonSet", pod(generated("agent-"), "DaemonSet", "agent"), "agent", "agent"),
    ("DaemonSet, long", pod(generated(f"{LONG}-agent-"), "DaemonSet", f"{LONG}-agent"), f"{LONG}-agent", None),
    ("CronJob", job(f"backup-{NOW // 60}"), "backup", "backup"),
    ("CronJob, long", job(f"{LONG[:50]}-{NOW // 60}"), LONG[:50], None),
    ("CronJob, a day late", job(f"late-{NOW // 60 - 1500}"), "late", "late"),
    ("CronJob, started from Argo CD", job(f"manual-{time.strftime('%y%m%d%H%M', time.gmtime(NOW))}"), "manual", None),
    ("Job", job("migrate"), "migrate", "migrate"),
    ("Job ending in a date", job("import-20261230"), "import-20261230", None),
    ("KEDA ScaledJob", job("consumer-x9k2p", **{"scaledjob.keda.sh/name": "consumer"}), "consumer", None),
    ("Argo Rollout", rollout("canary"), "canary", "canary"),
    ("Argo Rollout, long", rollout(f"canary-{LONG}"), f"canary-{LONG}", None),
    ("control plane pod", pod(f"kube-apiserver-{NODE}", "Node", NODE), "kube-apiserver", "kube-apiserver"),
    ("Strimzi", pod("events-kafka-0", "StrimziPodSet", "events-kafka"), "events-kafka", "events-kafka"),
    ("pod without an owner", pod("toolbox"), "toolbox", "toolbox"),
]
CONTAINERS = ("app", "sidecar")


def prepare():
    for d in ("pods", "positions", "out"):
        shutil.rmtree(d, ignore_errors=True)
        os.mkdir(d)
    config = json.load(open("chart-config.json"))
    logs = config["service"]["pipelines"]["logs"]
    # The logs pipeline as it is in the chart, but with the fake API and a file instead of Loki.
    if "k8s_attributes" in config["processors"]:
        config["processors"]["k8s_attributes"]["auth_type"] = "kubeConfig"
    config["exporters"]["file"] = {"path": "/work/out/logs.json", "flush_interval": "200ms"}
    logs["exporters"] = ["file"]
    config["service"]["pipelines"] = {"logs": logs}
    json.dump(config, open("config.json", "w"))
    json.dump({"apiVersion": "v1", "kind": "Config", "current-context": "c",
               "clusters": [{"name": "c", "cluster": {"server": "http://api:8001"}}],
               "users": [{"name": "c", "user": {}}],
               "contexts": [{"name": "c", "context": {"cluster": "c", "user": "c"}}]}, open("kubeconfig.json", "w"))


class Api(BaseHTTPRequestHandler):
    """Serves pods and nothing else, like the ClusterRole."""
    watched = False

    def log_message(self, *args):
        pass

    def reply(self, code, body):
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())

    def do_GET(self):
        url = urlparse(self.path)
        query = parse_qs(url.query)
        if url.path == "/watched":
            return self.reply(200 if Api.watched else 404, {})
        if API != "up" or url.path != "/api/v1/pods" or "sendInitialEvents" in query:
            return self.reply(403, {"kind": "Status", "apiVersion": "v1", "status": "Failure", "reason": "Forbidden", "code": 403})
        if "watch" in query:
            Api.watched = True
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.flush()
            time.sleep(300)
            return
        self.reply(200, {"kind": "PodList", "apiVersion": "v1", "metadata": {"resourceVersion": "1"}, "items": [c[1] for c in CASES]})


def wait(what, seconds, ready):
    end = time.time() + seconds
    while not ready():
        if time.time() > end:
            sys.exit(f"FAIL: {what} not seen within {seconds} s")
        time.sleep(0.5)


def watched():
    try:
        return urllib.request.urlopen("http://api:8001/watched").status == 200
    except OSError:
        return False


def read():
    """{(pod, container): resource attributes} of the lines the collector wrote."""
    found = {}
    if os.path.exists("out/logs.json"):
        for batch in open("out/logs.json"):
            for r in json.loads(batch)["resourceLogs"] if batch.endswith("\n") else []:
                attrs = {a["key"]: a["value"].get("stringValue") for a in r["resource"]["attributes"]}
                found[attrs["k8s.pod.name"], attrs["k8s.container.name"]] = attrs
    return found


def check(api):
    if api == "up":
        wait("the collector's watch on pods", 15, watched)
    for _, p, *_ in CASES:
        for c in CONTAINERS:
            d = f"pods/ns_{p['metadata']['name']}_uid/{c}"
            os.makedirs(d)
            with open(f"{d}/0.log", "w") as f:
                # The collector takes files that start with the same text for one file.
                f.write(time.strftime(f"%Y-%m-%dT%H:%M:%S.000000000Z stdout F {d}\n", time.gmtime()))
    wait("all log lines", 30, lambda: len(read()) == len(CASES) * len(CONTAINERS))
    found, failed = read(), 0
    for what, p, with_api, without_api in CASES:
        expected = with_api if api == "up" else without_api
        for c in CONTAINERS:
            attrs = found[p["metadata"]["name"], c]
            name = attrs["service.name"]
            ok = set(attrs) == LABELS and expected in (name, None)
            failed += not ok
            if not ok or c == "app":
                print("ok  " if ok else "FAIL", f"{what}: {name}" + ("" if ok else f", expected {expected}; labels {sorted(attrs)}"))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    if sys.argv[1] == "prepare":
        prepare()
    elif sys.argv[1] == "serve":
        API = sys.argv[2]
        ThreadingHTTPServer(("", 8001), Api).serve_forever()
    else:
        check(sys.argv[2])
