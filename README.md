# KubeBerth Official Plugins

Official plugin catalog, declarative packages, and release index for **[KubeBerth](https://github.com/kubeberth/kubeberth)** — the AI-Governed Kubernetes Deployment Platform.

## Starter Official Plugins (`v0.1.0`)

| Plugin ID | Tier | Type | Description |
|---|---|---|---|
| `envoy-gateway` | Tier 1 (`infrastructure`) | `route-provider` | Installs Kubernetes Gateway API Experimental CRDs (`HTTPRoute` v1 + `TCPRoute` v1alpha2), Envoy Gateway controller, and `GatewayClass: eg`. |
| `local-registry` | Tier 1 (`infrastructure`) | `registry-provider` | Deploys a lightweight in-cluster OCI registry (CNCF Zot) backed by PVC and registers it for KubeBerth spaces & in-cluster builds. |
| `im-notifier` | Tier 1 (`infrastructure`) | `approval-notifier` | Pre-configured Feishu (飞书), DingTalk (钉钉), and WeCom (企业微信) approval & lifecycle notification templates with HMAC signing. |
| `kaniko-builder` | Tier 2 (`space`) | `builder-provider` | Enables zero-local-Docker in-cluster container image builds from Git inside any Project Space with China mirror support. |
| `helm-delivery` | Tier 2 / Tier 3 (`space`) | `delivery-provider` | White-box Helm Chart capture, parameter extraction, and offline air-gapped bundle export powered by KubeBerth's built-in engine. |

## How Installation Works (Online & Air-Gapped)

- **Online (GitHub Pages / Custom Mirror)**: KubeBerth's Plugin Center fetches `index.json` (default: `https://kubeberth.github.io/plugins/index.json` or any custom/China mirror URL) and installs any plugin in 1 click.
- **Offline (Air-Gapped ToB)**: Download any `<plugin-id>-<version>.tgz` from GitHub Releases and upload it directly in KubeBerth's Plugin Center (**Import Offline Package**).
- **China Image Acceleration**: Every plugin declares explicit `images[]` mappings (`upstream` → `chinaMirror` such as `registry.cn-hangzhou.aliyuncs.com/kubeberth/...` or `docker.1ms.run/...`). When China acceleration is enabled during installation, KubeBerth automatically rewrites manifest image references.

## Local Build & Packaging

```bash
python3 scripts/build-index.py --base-url https://github.com/kubeberth/plugins/releases/latest/download
```

This validates every `plugins/*/plugin.yaml`, packages `dist/<id>-<version>.tgz`, computes SHA256 checksums, and regenerates `index.json`.

## License

Apache License 2.0 (see `LICENSE`).
