{{/* requests and limits of one entry of monitoring_resources. storage: an ephemeral-storage request (optional),
also its limit with storageLimit. */}}
{{- define "monitoring.resources" -}}
{{- $e := .entry }}
{{- $requests := dict }}
{{- $limits := dict }}
{{- with $e.cpu_request }}{{ $_ := set $requests "cpu" . }}{{ end }}
{{- with $e.memory_request }}{{ $_ := set $requests "memory" . }}{{ end }}
{{- with .storage }}{{ $_ := set $requests "ephemeral-storage" . }}{{ end }}
{{- with $e.cpu_limit }}{{ $_ := set $limits "cpu" . }}{{ end }}
{{- with $e.memory_limit }}{{ $_ := set $limits "memory" . }}{{ end }}
{{- if .storageLimit }}{{ $_ := set $limits "ephemeral-storage" .storage }}{{ end }}
{{- $out := dict }}
{{- with $requests }}{{ $_ := set $out "requests" . }}{{ end }}
{{- with $limits }}{{ $_ := set $out "limits" . }}{{ end }}
{{- toYaml $out }}
{{- end }}

{{/* A Kubernetes memory amount such as 2Gi, 1229Mi or 2G, as a whole number of MiB */}}
{{- define "monitoring.mib" -}}
{{- $unit := regexFind "[A-Za-z]*$" . }}
{{- $mib := dict "Ki" (divf 1 1024) "Mi" 1 "Gi" 1024 "k" (divf 1e3 1048576) "M" (divf 1e6 1048576) "G" (divf 1e9 1048576) "" (divf 1 1048576) }}
{{- mulf (trimSuffix $unit . | float64) (get $mib $unit) | int }}
{{- end }}

{{/* Size in MiB of a memcached cache for a memory limit. A full memcached was seen to go 50 MiB over its size. */}}
{{- define "monitoring.cacheMiB" -}}
{{- $mib := include "monitoring.mib" . | int }}
{{- min (divf $mib 1.2 | int) (sub $mib 128) }}
{{- end }}

{{/* The Prometheus operator deletes the running pods when a request is above its limit, so stop here instead. */}}
{{- define "monitoring.checkOperatorPods" -}}
{{- range $name := list "server" "alertmanager" "thanos_sidecar" "config_reloader" }}
{{- $e := get $.Values.monitoring_resources.prometheus $name }}
{{- if and $e.memory_request $e.memory_limit (gt (include "monitoring.mib" $e.memory_request | int) (include "monitoring.mib" $e.memory_limit | int)) }}
{{- fail (printf "monitoring_resources.prometheus.%s: memory_request %s is above memory_limit %s" $name $e.memory_request $e.memory_limit) }}
{{- end }}
{{- end }}
{{- end }}
