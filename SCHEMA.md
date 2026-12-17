# KubeBerth Plugin Package & Index Specification (`v1alpha1`)

This document defines the exact contract shared between **`kubeberth/plugins`** (catalog & `.tgz` packages) and **`kubeberth/kubeberth`** (Plugin Center online/offline installer).

---

## 1. Package Layout (`<id>-<version>.tgz`)

```text
<plugin-id>/
├── plugin.yaml          # Required declarative plugin manifest
├── README.md            # Optional bilingual documentation
└── manifests/           # Optional K8s YAML manifests (for installMode: k8s-manifest)
    └── install.yaml
```

## 2. `plugin.yaml` Schema

```yaml
apiVersion: kubeberth.io/v1alpha1
kind: PluginPackage
metadata:
  id: envoy-gateway                # Unique lowercase slug
  name: envoy-gateway
  displayName: Envoy Gateway (Gateway API)
  displayNameZh: Envoy Gateway 网关控制器
  version: 0.1.0
  category: gateway                # gateway | registry | notification | builder | delivery
  license: Apache-2.0
  homepage: https://github.com/kubeberth/plugins/tree/main/plugins/envoy-gateway
  description: "..."
  descriptionZh: "..."
spec:
  type: route-provider             # route-provider | registry-provider | approval-notifier | builder-provider | delivery-provider | ui-page | proxy-guardrail | audit-sink
  displayTier: infrastructure      # infrastructure (Tier 1) | space (Tier 2) | global (Tier 3)
  gatewayKind: envoy-gateway       # Optional: gateway-api | envoy-gateway | kong | istio | traefik
  installMode: k8s-manifest        # k8s-manifest | builtin-capability | webhook-config
  targetNamespace: envoy-gateway-system
  uiSlots: []                      # sidebar | space-tab | cluster-tab
  capabilities: []                 # EventBus / feature capabilities
  aiTools: []                      # Dynamic OpenAPI tools injected into SKILL.md
  images:                          # Explicit image list for China acceleration & offline bundling
    - name: gateway
      upstream: docker.io/envoyproxy/gateway:v1.2.6
      chinaMirror: registry.cn-hangzhou.aliyuncs.com/kubeberth/envoy-gateway:v1.2.6
      fallbackMirror: docker.1ms.run/envoyproxy/gateway:v1.2.6
  manifests:                       # Applied in order when installMode == k8s-manifest
    - url: https://github.com/kubernetes-sigs/gateway-api/releases/download/v1.2.1/experimental-install.yaml
      optional: false
    - path: manifests/install.yaml
  configSchema:                    # Dynamic form fields rendered in KubeBerth UI on install/configure
    - key: storageSize
      label: Storage Size
      labelZh: 存储容量
      type: string                 # string | number | boolean | select | secret
      default: "20Gi"
      required: true
```

## 3. `index.json` Catalog Format

Hosted on GitHub Pages (`https://kubeberth.github.io/plugins/index.json`) or any custom mirror:

```json
{
  "apiVersion": "kubeberth.io/v1alpha1",
  "generatedAt": "2026-12-17T03:00:00Z",
  "repository": "https://github.com/kubeberth/plugins",
  "plugins": [
    {
      "id": "envoy-gateway",
      "name": "envoy-gateway",
      "displayName": "Envoy Gateway (Gateway API)",
      "displayNameZh": "Envoy Gateway 网关控制器",
      "version": "0.1.0",
      "category": "gateway",
      "type": "route-provider",
      "displayTier": "infrastructure",
      "gatewayKind": "envoy-gateway",
      "installMode": "k8s-manifest",
      "targetNamespace": "envoy-gateway-system",
      "description": "...",
      "descriptionZh": "...",
      "uiSlots": [],
      "capabilities": ["route-provider", "gateway-api-http", "gateway-api-tcp"],
      "aiTools": [],
      "images": [...],
      "configSchema": [...],
      "packageUrl": "https://github.com/kubeberth/plugins/releases/latest/download/envoy-gateway-0.1.0.tgz",
      "sha256": "<hex>",
      "sizeBytes": 1234
    }
  ]
}
```
