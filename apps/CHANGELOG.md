# Changelog

## [0.26.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.25.0...v0.26.0) (2027-01-02)


### Features

* keep the working files of Thanos on an emptyDir instead of PVCs ([#644](https://github.com/GlueOps/k8s-monitoring-helm/issues/644)) ([52504d5](https://github.com/GlueOps/k8s-monitoring-helm/commit/52504d5277925664e20d042d71a203d20bf856a2))

## [0.25.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.24.0...v0.25.0) (2027-01-02)


### Features

* **deps:** update the monitoring stack to the newest versions ([#642](https://github.com/GlueOps/k8s-monitoring-helm/issues/642)) ([bddee25](https://github.com/GlueOps/k8s-monitoring-helm/commit/bddee25882228167757a0513d11b2adadd7eae6e))

## [0.24.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.23.0...v0.24.0) (2027-01-02)


### ⚠ BREAKING CHANGES

* load log alert rules from ConfigMaps instead of a controller ([#639](https://github.com/GlueOps/k8s-monitoring-helm/issues/639))

### Features

* **deps:** update grafana-dashboards to 0.9.0 ([#641](https://github.com/GlueOps/k8s-monitoring-helm/issues/641)) ([970a7ee](https://github.com/GlueOps/k8s-monitoring-helm/commit/970a7ee8c04854758e04a51830f840855918fe9b))
* load log alert rules from ConfigMaps instead of a controller ([#639](https://github.com/GlueOps/k8s-monitoring-helm/issues/639)) ([5adba82](https://github.com/GlueOps/k8s-monitoring-helm/commit/5adba829da5ccf4a2df6498c2254d565d71aeb8e))

## [0.23.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.22.0...v0.23.0) (2027-01-02)


### ⚠ BREAKING CHANGES

* set the CPU and memory of every container in one place ([#636](https://github.com/GlueOps/k8s-monitoring-helm/issues/636))

### Features

* set the CPU and memory of every container in one place ([#636](https://github.com/GlueOps/k8s-monitoring-helm/issues/636)) ([646c2b1](https://github.com/GlueOps/k8s-monitoring-helm/commit/646c2b15823682c331440053797102b2aefb419d))

## [0.22.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.21.1...v0.22.0) (2027-01-01)


### Features

* use less memory for the Loki caches and Kafka ([#634](https://github.com/GlueOps/k8s-monitoring-helm/issues/634)) ([fdb54bb](https://github.com/GlueOps/k8s-monitoring-helm/commit/fdb54bbb6a78cf256fe84b9878507b421895053b))

## [0.21.1](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.21.0...v0.21.1) (2027-01-01)


### Dependencies

* update ip-aggs-streams to v0.2.1 ([#632](https://github.com/GlueOps/k8s-monitoring-helm/issues/632)) ([2f8ee4d](https://github.com/GlueOps/k8s-monitoring-helm/commit/2f8ee4dff5cb4fec8d0eb39d155560dcef206cf0))

## [0.21.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.20.0...v0.21.0) (2027-01-01)


### ⚠ BREAKING CHANGES

* run the Go version of ip-agg-streams ([#630](https://github.com/GlueOps/k8s-monitoring-helm/issues/630))

### Features

* run the Go version of ip-agg-streams ([#630](https://github.com/GlueOps/k8s-monitoring-helm/issues/630)) ([eb182b6](https://github.com/GlueOps/k8s-monitoring-helm/commit/eb182b637b28b034c293fba6e215f88d8a03d7cb))

## [0.20.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.19.0...v0.20.0) (2026-12-31)


### Features

* **prometheus:** use emptyDir instead of a PVC ([#625](https://github.com/GlueOps/k8s-monitoring-helm/issues/625)) ([2a9fbeb](https://github.com/GlueOps/k8s-monitoring-helm/commit/2a9fbeb666ba189e4adba4ce8869cb93c4175569))

## [0.19.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.18.0...v0.19.0) (2026-12-31)


### Features

* update the dashboards to 0.8.0 and otel-resources to 1.7.1 ([#623](https://github.com/GlueOps/k8s-monitoring-helm/issues/623)) ([f66d36c](https://github.com/GlueOps/k8s-monitoring-helm/commit/f66d36cc353da7d80578a0595d5a1bf7f63219a4))

## [0.18.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.17.0...v0.18.0) (2026-12-30)


### Features

* update the dashboards to 0.7.0 ([#621](https://github.com/GlueOps/k8s-monitoring-helm/issues/621)) ([ab80281](https://github.com/GlueOps/k8s-monitoring-helm/commit/ab80281b25296a189af2f4ad668e73b833f202e3))

## [0.17.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.16.0...v0.17.0) (2026-12-30)


### Features

* take the app names of logs from Kubernetes ([#619](https://github.com/GlueOps/k8s-monitoring-helm/issues/619)) ([9674ad9](https://github.com/GlueOps/k8s-monitoring-helm/commit/9674ad9055a33d26d03eacccdf98fec79cb628a4))

## [0.16.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.15.4...v0.16.0) (2026-12-29)


### Features

* give the Loki and Tempo data sources and the customer dashboards readable ids ([#616](https://github.com/GlueOps/k8s-monitoring-helm/issues/616)) ([ab0823e](https://github.com/GlueOps/k8s-monitoring-helm/commit/ab0823e058879ccbbfdbfc9532c76ab6fdc292d7))

## [0.15.4](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.15.3...v0.15.4) (2026-12-29)


### Bug Fixes

* keep login and S3 secrets out of ConfigMaps, send logged-out Grafana tabs to the login page ([#614](https://github.com/GlueOps/k8s-monitoring-helm/issues/614)) ([108d0c7](https://github.com/GlueOps/k8s-monitoring-helm/commit/108d0c7f0c31a5635002ecc98c74c0c9010f09f3))

## [0.15.3](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.15.2...v0.15.3) (2026-12-29)


### Bug Fixes

* update the dashboards to 0.5.2 ([#612](https://github.com/GlueOps/k8s-monitoring-helm/issues/612)) ([c558411](https://github.com/GlueOps/k8s-monitoring-helm/commit/c558411ec697ee269f7d2257f66051f874e4ca9f))

## [0.15.2](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.15.1...v0.15.2) (2026-12-29)


### Bug Fixes

* update the dashboards to 0.5.1 ([#610](https://github.com/GlueOps/k8s-monitoring-helm/issues/610)) ([97952ad](https://github.com/GlueOps/k8s-monitoring-helm/commit/97952ad6792ae875be3ff8598a80acb48c0d5251))

## [0.15.1](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.15.0...v0.15.1) (2026-12-29)


### Documentation

* document that trace graphs cover at most 3 hours ([#607](https://github.com/GlueOps/k8s-monitoring-helm/issues/607)) ([f83afb8](https://github.com/GlueOps/k8s-monitoring-helm/commit/f83afb88b93b064664d1a0321c62c047dafbd256))

## [0.15.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.14.0...v0.15.0) (2026-12-29)


### Features

* update dashboards to 0.5.0 ([#605](https://github.com/GlueOps/k8s-monitoring-helm/issues/605)) ([1b0ccbe](https://github.com/GlueOps/k8s-monitoring-helm/commit/1b0ccbeaa8a0ac2deab51a28ff66ee44d53a5f05))

## [0.14.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.13.1...v0.14.0) (2026-12-29)


### Features

* update dashboards to 0.4.0 ([#603](https://github.com/GlueOps/k8s-monitoring-helm/issues/603)) ([160f3d2](https://github.com/GlueOps/k8s-monitoring-helm/commit/160f3d22869a667c4ba97959ca25e4a98443f8bc))

## [0.13.1](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.13.0...v0.13.1) (2026-12-29)


### Bug Fixes

* **loki:** cut the copies of a log at the same line, so only one is uploaded ([#600](https://github.com/GlueOps/k8s-monitoring-helm/issues/600)) ([f52d75c](https://github.com/GlueOps/k8s-monitoring-helm/commit/f52d75c4c537bae94a74f97398e9a4328bce3ccd))
* update dashboards to 0.3.2 ([#601](https://github.com/GlueOps/k8s-monitoring-helm/issues/601)) ([85136f1](https://github.com/GlueOps/k8s-monitoring-helm/commit/85136f135752c1ccf962f6349df878824a237687))

## [0.13.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.12.0...v0.13.0) (2026-12-28)


### Features

* hide URL parameters in traces, count only real requests, and update Top IPs ([#598](https://github.com/GlueOps/k8s-monitoring-helm/issues/598)) ([bbc6db1](https://github.com/GlueOps/k8s-monitoring-helm/commit/bbc6db12711d04b7cd512d1f8722263a7e1341a7))

## [0.12.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.11.1...v0.12.0) (2026-12-28)


### Features

* **grafana:** connect both Grafanas to Alertmanager ([#596](https://github.com/GlueOps/k8s-monitoring-helm/issues/596)) ([b676b16](https://github.com/GlueOps/k8s-monitoring-helm/commit/b676b161229b5c9bcdc1eb593e1777b427376ff3))

## [0.11.1](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.11.0...v0.11.1) (2026-12-28)


### Bug Fixes

* write fewer log files to S3, and close off secrets and tokens in Grafana and Prometheus ([#594](https://github.com/GlueOps/k8s-monitoring-helm/issues/594)) ([8d7dc92](https://github.com/GlueOps/k8s-monitoring-helm/commit/8d7dc924b9110b03cfc08f754295de881f04f368))

## [0.11.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.10.0...v0.11.0) (2026-12-28)


### Features

* only let known clients into the monitoring namespace, and correct the customer dashboards ([#590](https://github.com/GlueOps/k8s-monitoring-helm/issues/590)) ([e0222b2](https://github.com/GlueOps/k8s-monitoring-helm/commit/e0222b27314fbd220e0613e9efb7bf50844a8a14))

## [0.10.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.9.0...v0.10.0) (2026-12-28)


### Features

* show the top 10 IPs as a table on Kubernetes Overview ([#588](https://github.com/GlueOps/k8s-monitoring-helm/issues/588)) ([641cf6c](https://github.com/GlueOps/k8s-monitoring-helm/commit/641cf6c6e26417f4be4e509f223c5c305e61f262))

## [0.9.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.8.4...v0.9.0) (2026-12-28)


### Features

* count the visitors of Python, .NET and nginx apps in Top IPs ([#586](https://github.com/GlueOps/k8s-monitoring-helm/issues/586)) ([379fd9e](https://github.com/GlueOps/k8s-monitoring-helm/commit/379fd9ed60e4d46bce473c534f9c902a1c451323))

## [0.8.4](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.8.3...v0.8.4) (2026-12-28)


### Bug Fixes

* count only outside clients in Top IPs (collector 1.3.1) ([#584](https://github.com/GlueOps/k8s-monitoring-helm/issues/584)) ([c887554](https://github.com/GlueOps/k8s-monitoring-helm/commit/c88755430d6d0066a3cd494598ac180cfd3c3ae4))

## [0.8.3](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.8.2...v0.8.3) (2026-12-28)


### Bug Fixes

* name what alerts are about, run two OTel operator pods, update collector and dashboards ([#582](https://github.com/GlueOps/k8s-monitoring-helm/issues/582)) ([a033920](https://github.com/GlueOps/k8s-monitoring-helm/commit/a03392060a40da403e09b0d41ef8d88674c0fdd1))

## [0.8.2](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.8.1...v0.8.2) (2026-12-28)


### Bug Fixes

* raise limits that are too low for large clusters and repair two alerts ([#578](https://github.com/GlueOps/k8s-monitoring-helm/issues/578)) ([5655d0d](https://github.com/GlueOps/k8s-monitoring-helm/commit/5655d0dad7153fb223c9fda24dcdbe2495c3a3c1))

## [0.8.1](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.8.0...v0.8.1) (2026-12-28)


### Bug Fixes

* **loki:** stop sending requests to the pods of a dead node ([#576](https://github.com/GlueOps/k8s-monitoring-helm/issues/576)) ([0081684](https://github.com/GlueOps/k8s-monitoring-helm/commit/0081684bce4ea30deb791a166f5e63b198155741))

## [0.8.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.7.1...v0.8.0) (2026-12-27)


### Features

* run Loki in distributed mode, ready for Loki 4 ([#574](https://github.com/GlueOps/k8s-monitoring-helm/issues/574)) ([50f7706](https://github.com/GlueOps/k8s-monitoring-helm/commit/50f77063c5cb74a1ff1a72ec7e55070ef04abd7c))

## [0.7.1](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.7.0...v0.7.1) (2026-12-27)


### Bug Fixes

* send Loki's log alerts to Alertmanager ([#572](https://github.com/GlueOps/k8s-monitoring-helm/issues/572)) ([c969a6b](https://github.com/GlueOps/k8s-monitoring-helm/commit/c969a6b608b540a40bce78aef7c205e84c03e8dd))

## [0.7.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.6.0...v0.7.0) (2026-12-27)


### Features

* pull every chart and image through the GlueOps registry caches ([#526](https://github.com/GlueOps/k8s-monitoring-helm/issues/526)) ([c615356](https://github.com/GlueOps/k8s-monitoring-helm/commit/c6153569931183560613feea1b0cf77b2c5af3e2))

## [0.6.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.5.0...v0.6.0) (2026-12-27)


### Features

* run the monitoring stack only on the platform nodes ([#524](https://github.com/GlueOps/k8s-monitoring-helm/issues/524)) ([426cab1](https://github.com/GlueOps/k8s-monitoring-helm/commit/426cab13e166899400ee5ebe33173cc57da928a9))

## [0.5.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.4.2...v0.5.0) (2026-12-27)


### Features

* collect logs from every node and keep them across collector restarts ([#522](https://github.com/GlueOps/k8s-monitoring-helm/issues/522)) ([b64bb01](https://github.com/GlueOps/k8s-monitoring-helm/commit/b64bb01642cce92bdf71813ba7ce282236448236))

## [0.4.2](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.4.1...v0.4.2) (2026-12-27)


### Bug Fixes

* strip the container runtime prefix from logs and drop the Ingress by Host dashboard ([#520](https://github.com/GlueOps/k8s-monitoring-helm/issues/520)) ([ee5e7ce](https://github.com/GlueOps/k8s-monitoring-helm/commit/ee5e7ce2276fd27f7276c2c23fb89295ba6f5e48))

## [0.4.1](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.4.0...v0.4.1) (2026-12-27)


### Bug Fixes

* **alerts:** ignore inventory-agent snapshot pods and OS-patch apply jobs ([#517](https://github.com/GlueOps/k8s-monitoring-helm/issues/517)) ([8326b4b](https://github.com/GlueOps/k8s-monitoring-helm/commit/8326b4b53a99aae88d33f3bdc6c60e8c4912b546))

## [0.4.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.3.1...v0.4.0) (2026-12-27)


### Features

* pull the Grafana dashboards from their new OCI chart ([#515](https://github.com/GlueOps/k8s-monitoring-helm/issues/515)) ([28f1405](https://github.com/GlueOps/k8s-monitoring-helm/commit/28f1405171ed0f110d07bf747f0628a988fe810f))

## [0.3.1](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.3.0...v0.3.1) (2026-12-27)


### Documentation

* remove old values from the comments in values.yaml ([#471](https://github.com/GlueOps/k8s-monitoring-helm/issues/471)) ([394a215](https://github.com/GlueOps/k8s-monitoring-helm/commit/394a21562de4f1e9aab1f1d5a253953cdb986534))

## [0.3.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.2.0...v0.3.0) (2026-12-27)


### ⚠ BREAKING CHANGES

* `otel.collector.repoURL`, `otel.collector.targetRevision` and `otel.collector.path` are removed and ignored if set. The collector chart is pinned in `app-otel-collectors.yaml`.

### Features

* pull charts from OCI registries ([#467](https://github.com/GlueOps/k8s-monitoring-helm/issues/467)) ([d201d6e](https://github.com/GlueOps/k8s-monitoring-helm/commit/d201d6ecd3a3fdbb289decbd82d25da37b8526bc))

## [0.2.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.1.0...v0.2.0) (2026-12-27)


### ⚠ BREAKING CHANGES

* kube-prometheus-stack 93.1.1 and opentelemetry-operator v0.165.0 need the CRDs from GlueOps/platform-crds#93 (branch `feat/otel-20260902` until it is released) applied by `captain_utils → crds` before this chart is synced. With older CRDs, the API server prunes the fields the new operator and Prometheus operator write. The Loki gateway Service is renamed from `glueops-core-loki-gateway` to `loki-gateway`; anything outside this chart that uses the old address must be updated. The gateway also no longer exposes operational endpoints such as `/ring`, `/config` and `/flush`; use a port-forward. The collector chart renames the platform `Instrumentation` to `default-unpinned`; pods annotated with the old name must be updated.

### Features

* add ip-agg-streams app, drop client IP span-metric dimensions, move Loki and Grafana charts to grafana-community, bump dependencies ([#432](https://github.com/GlueOps/k8s-monitoring-helm/issues/432)) ([837d31e](https://github.com/GlueOps/k8s-monitoring-helm/commit/837d31eae54def07ae8d0b63d1827508578b3843))
* **otel:** use the operator's default auto-instrumentation images via the ghcr mirror ([#398](https://github.com/GlueOps/k8s-monitoring-helm/issues/398)) ([34e12c0](https://github.com/GlueOps/k8s-monitoring-helm/commit/34e12c00b80702adb72c179ec9079b747ccba506))
* **tempo:** upgrade to Tempo 3.1.1 with a single-broker Kafka on emptyDir ([#402](https://github.com/GlueOps/k8s-monitoring-helm/issues/402)) ([26a947d](https://github.com/GlueOps/k8s-monitoring-helm/commit/26a947dbfe5055ed063a4eac2fcfd3353271396b))


### Bug Fixes

* point to main again ([f60a00a](https://github.com/GlueOps/k8s-monitoring-helm/commit/f60a00a19483ea1c0e3298e52c6a7f1f39e81930))
* pointing to stable branch ([366ff32](https://github.com/GlueOps/k8s-monitoring-helm/commit/366ff32e020a8680b6ec96d623a8d41454779ef6))

## [0.1.0](https://github.com/GlueOps/k8s-monitoring-helm/compare/v0.0.1...v0.1.0) (2026-10-28)


### ⚠ BREAKING CHANGES

* deploy only on clusters where `captain_utils -> crds` has applied a platform-crds release carrying kube-prometheus-stack 86.1.0 and the opentelemetry-operator v0.152.0 CRDs (platform-crds#68). The bundle serves OpenTelemetryCollector only as v1beta1.

### Features

* adding alerts argocd app ([76a2586](https://github.com/GlueOps/k8s-monitoring-helm/commit/76a2586fdc4ff0bdd5f5df9d5cf0613e0e761250))
* let CLI tools authenticate to grafana-dev with a Dex token ([#353](https://github.com/GlueOps/k8s-monitoring-helm/issues/353)) ([b7a003c](https://github.com/GlueOps/k8s-monitoring-helm/commit/b7a003cae9ba523a1784df1976eb7c8429563ac7))
* monitoring fixes — Tempo, Loki retention, Thanos compactor, ServerSideApply, drop bundled Grafana ([#364](https://github.com/GlueOps/k8s-monitoring-helm/issues/364)) ([547ce2b](https://github.com/GlueOps/k8s-monitoring-helm/commit/547ce2b6c6b2f57b3a90d1428a7537bd09d8c7c8))
* stop installing CRDs from the monitoring app-of-apps (CRDs come from platform-crds) ([#347](https://github.com/GlueOps/k8s-monitoring-helm/issues/347)) ([d4c4fe2](https://github.com/GlueOps/k8s-monitoring-helm/commit/d4c4fe270a6d456e7af05d5516146fa0bb931678))
* update app to 0.13.0 #minor ([#288](https://github.com/GlueOps/k8s-monitoring-helm/issues/288)) ([71765c7](https://github.com/GlueOps/k8s-monitoring-helm/commit/71765c738abd713bc68bb651e7f2caa915356014))
* update app to 0.13.0 #minor ([#311](https://github.com/GlueOps/k8s-monitoring-helm/issues/311)) ([d38aa01](https://github.com/GlueOps/k8s-monitoring-helm/commit/d38aa01c035451c553097de5e0607262597d750e))
* update app to 0.14.1 #minor ([#324](https://github.com/GlueOps/k8s-monitoring-helm/issues/324)) ([62e9d42](https://github.com/GlueOps/k8s-monitoring-helm/commit/62e9d422cca05e8e5bf779a2415660f8f3f8f696))
* update app to 0.8.1 #minor ([#310](https://github.com/GlueOps/k8s-monitoring-helm/issues/310)) ([93907fd](https://github.com/GlueOps/k8s-monitoring-helm/commit/93907fdca77757ecfe118088120b5be66d98742e))
* update opentelemetry-operator to 0.114.1 #minor ([#301](https://github.com/GlueOps/k8s-monitoring-helm/issues/301)) ([85821c9](https://github.com/GlueOps/k8s-monitoring-helm/commit/85821c9746c4da36f38fdc15273891579efab782))
* update otel/opentelemetry-collector-contrib to 0.153.0 #minor ([#300](https://github.com/GlueOps/k8s-monitoring-helm/issues/300)) ([d9b63bc](https://github.com/GlueOps/k8s-monitoring-helm/commit/d9b63bcbef1229f080c76ce42044a7d38e3eecdb))
* update tempo-distributed to 1.57.1 #minor ([#312](https://github.com/GlueOps/k8s-monitoring-helm/issues/312)) ([ad07422](https://github.com/GlueOps/k8s-monitoring-helm/commit/ad07422b9db60300eab2c0685e05d5396a282ca3))
* update tempo-distributed to 1.61.3 #minor ([#252](https://github.com/GlueOps/k8s-monitoring-helm/issues/252)) ([cb8d978](https://github.com/GlueOps/k8s-monitoring-helm/commit/cb8d9789fe51f8cbf4b9de4086ad0861005315f4))


### Bug Fixes

* monitor etcd on port 2381 without creds ([#360](https://github.com/GlueOps/k8s-monitoring-helm/issues/360)) ([f813ef8](https://github.com/GlueOps/k8s-monitoring-helm/commit/f813ef898e65172620e5b24f054560ea907f15f5))
* remove pomerium references since we switched to ingress-nginx/oauth2-proxy ([62f2d7d](https://github.com/GlueOps/k8s-monitoring-helm/commit/62f2d7d37b5d2f36cff0b0143607fbd8d2ea118c))
* review follow-ups — explicit CompositeController name, no credential defaults, README corrections ([#352](https://github.com/GlueOps/k8s-monitoring-helm/issues/352)) ([23954a2](https://github.com/GlueOps/k8s-monitoring-helm/commit/23954a263c3610677cab419ab9234fb2bdb6b82d))


### Miscellaneous Chores

* **fallback:** update ghcr.io/open-telemetry/opentelemetry-operator/opentelemetry-operator ([#313](https://github.com/GlueOps/k8s-monitoring-helm/issues/313)) ([39d3084](https://github.com/GlueOps/k8s-monitoring-helm/commit/39d3084d5795abb11c8640815dd13747a97d82a3))
* **patch:** update docker.io/grafana/grafana to 11.4.8 #patch ([#257](https://github.com/GlueOps/k8s-monitoring-helm/issues/257)) ([68a4b40](https://github.com/GlueOps/k8s-monitoring-helm/commit/68a4b40628897e35598ffd2bf29bc06089c43460))
* **patch:** update grafana to 8.13.2 #patch ([#258](https://github.com/GlueOps/k8s-monitoring-helm/issues/258)) ([12c3a22](https://github.com/GlueOps/k8s-monitoring-helm/commit/12c3a226dc744a86f5f6800f9e280f9c50ab12fe))
* **pindigest:** update ghcr.io/glueops/metacontroller-operator-loki-rule-group to edf1ab4 #patch ([#256](https://github.com/GlueOps/k8s-monitoring-helm/issues/256)) ([2e98ab9](https://github.com/GlueOps/k8s-monitoring-helm/commit/2e98ab9aed5db1eb281ee7784a3a7e84c28249fe))
