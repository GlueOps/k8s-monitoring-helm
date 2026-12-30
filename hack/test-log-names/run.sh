#!/usr/bin/env bash
# Checks the app name (service.name) the collector gives the logs of each kind of workload. Runs the collector config of
# the otel-resources chart on the collector image, both as pinned in this repo, with fake pods. Only needs Docker.
# Usage: hack/test-log-names/run.sh [path to an unpacked otel-resources chart]
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
apps="$here/../../apps"
work="$(mktemp -d "$here/work.XXXXXX")"
id="log-names-$$"
node=ip-10-0-0-1 # ends in a number, which the guess from the pod name would cut off
now="$(date +%s)" # some pod names contain the time, so all containers need the same one
python=python:3.12-alpine@sha256:3ed2b2d6f92e4b4fce1ae0ea0e6759f05799626387ec288962e947565ab7d3dc
helm=alpine/helm:3.19.5@sha256:b1a7293aa1f89f1c234d223b9cfc441abe4af4b4534ae6ba11a4824f647771be
yq=mikefarah/yq:4.53.3@sha256:11a1f0b604b13dbbdc662260d8db6f644b22d8553122a25c1b5b2e8713ca6977

cleanup() {
  docker rm -f "$id-api" "$id-collector" "$id-check" >/dev/null 2>&1 || true
  docker network rm "$id" >/dev/null 2>&1 || true
  rm -rf "$work"
}
trap cleanup EXIT

run() { docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e NODE="$node" -e NOW="$now" -v "$work:/work" -w /work "$@"; }
yq_in() { run -i "$yq" "$@"; }

tag="$(yq_in '.otel.manager.collectorImage.tag' < "$apps/values.yaml")"
image="otel/opentelemetry-collector-contrib:$tag"
if [ $# -gt 0 ]; then
  mkdir "$work/otel-resources" && cp -r "$1/Chart.yaml" "$1/values.yaml" "$1/templates" "$work/otel-resources/"
else
  version="$(sed -n 's/^ *targetRevision: *//p' "$apps/templates/app-otel-collectors.yaml")"
  run "$helm" pull oci://ghcr.io/glueops/otel-resources-helm/otel-resources --version "$version" --untar
fi
echo "collector $tag, chart ${1:-$version}"
run "$helm" template otel-resources otel-resources --set captain_domain=example.com > "$work/rendered.yaml"
# The test sets it itself, and without it the collector doesn't start.
grep -q -- "- name: K8S_NODE_NAME" "$work/rendered.yaml" || { echo "FAIL: the chart doesn't set K8S_NODE_NAME"; exit 1; }
yq_in -o=json 'select(.kind == "OpenTelemetryCollector") | .spec.config' < "$work/rendered.yaml" > "$work/chart-config.json"

cp "$here/test.py" "$work/"
docker network create "$id" >/dev/null
for api in up down; do
  echo "== Kubernetes API $api"
  run "$python" python test.py prepare
  docker run -d --name "$id-api" --network "$id" --network-alias api -e NODE="$node" -e NOW="$now" -v "$work:/work:ro" "$python" \
    python -u /work/test.py serve "$api" >/dev/null
  docker run -d --name "$id-collector" --network "$id" -u "$(id -u):$(id -g)" --memory 512m \
    -e KUBECONFIG=/work/kubeconfig.json -e K8S_NODE_NAME="$node" \
    -v "$work:/work" -v "$work/pods:/var/log/pods:ro" -v "$work/positions:/run/otel-collector" \
    "$image" --config /work/config.json >/dev/null
  if ! run --name "$id-check" --network "$id" "$python" python test.py check "$api"; then
    docker logs "$id-collector" 2>&1 | grep -v '	info	' | tail -20 || true
    exit 1
  fi
  docker rm -f "$id-api" "$id-collector" >/dev/null
done
