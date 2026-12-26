# Cloud Cost Estimate

## Assumptions

This estimate compares two deployment options for the Churn Prediction API.

- Region: Azure East US (assumed for comparison).
- Usage period: 730 hours per month.
- Workload: small API with low-to-moderate traffic.
- AKS configuration: two small Linux worker nodes.
- Monitoring: Prometheus and Grafana.
- Prices are variable and must be verified using the Azure Pricing Calculator.

## Option 1: Azure Kubernetes Service (AKS)

| Component | Cost behavior |
|---|---|
| AKS control plane | Free tier has no control-plane charge; paid SLA tier may add a charge. |
| Two worker nodes | Fixed compute cost while nodes are running. |
| Managed disks | Monthly storage cost. |
| Load Balancer | Additional networking cost. |
| Monitoring | Additional cost if using Azure Monitor or managed monitoring services. |
| Container registry | Storage and image transfer costs may apply. |

AKS has a higher baseline cost because two worker nodes remain provisioned even when application traffic is low. It provides Kubernetes control and supports advanced deployment strategies.

## Option 2: Azure Container Apps

| Component | Cost behavior |
|---|---|
| Container compute | Consumption-based billing. |
| Memory | Billed according to allocated memory and runtime. |
| HTTP requests | Request charges may apply beyond the free grant. |
| Ingress | Included platform capability; networking and related resources may add costs. |
| Monitoring | Additional charges may apply depending on the monitoring solution. |

Azure Container Apps Consumption Plan can scale to zero. No application compute usage charges apply while the app has zero replicas. The platform also provides a monthly free grant of 180,000 vCPU-seconds, 360,000 GiB-seconds, and 2 million requests, subject to subscription terms.

## Comparison

| Factor | AKS | Azure Container Apps |
|---|---|---|
| Baseline cost | Higher | Lower for intermittent workloads |
| Scale to zero | Not for provisioned worker nodes | Supported |
| Kubernetes control | Full Kubernetes API | Managed platform abstraction |
| Operations | More management required | Less cluster management |
| Best suited for | Complex production workloads | Small APIs and variable traffic |

## Conclusion

Azure Container Apps is likely the more cost-effective option for this small Churn API when traffic is intermittent because it can scale to zero and charges primarily for actual resource consumption.

AKS is more suitable when full Kubernetes control, multiple services, custom networking, or advanced cluster-level configuration is required. Its continuously provisioned worker nodes create a higher baseline cost.

This is a comparative estimate, not a fixed quotation. Actual monthly costs depend on region, VM size, storage, traffic, monitoring retention, and network usage.

## Official Pricing References

- [Azure Kubernetes Service Pricing](https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/)
- [Azure Container Apps Pricing](https://azure.microsoft.com/en-us/pricing/details/container-apps/)
- [Azure Container Apps Billing](https://learn.microsoft.com/en-us/azure/container-apps/billing)
- [Azure Pricing Calculator](https://azure.microsoft.com/en-us/pricing/calculator/)

## Lab 6: LLM serving cost

| Setup | Model | Concurrency | TTFT median (s) | TTFT worst (s) | Tokens/s | $ per 1M tokens |
|---|---|---|---|---|---|---|
| Laptop, RTX 4050 (23% CPU / 77% GPU) | qwen3:4b-instruct | 1 | 0.06 | 0.08 | 17.0 | n/a |
| Laptop, RTX 4050 (23% CPU / 77% GPU) | qwen3:4b-instruct | 4 | 0.15 | 22.65 | 18.5 | n/a |
| Cloud size, 2 vCPU / 4 GiB (local) | qwen2.5:3b | 1 | 0.90 | 1.29 | 1.5 | 40.31 |
| Cloud size, 2 vCPU / 4 GiB (local) | qwen2.5:3b | 4 | 85.84 | 88.49 | 2.3 | 25.60 |

Price used: $0.216 per hour (Azure Container Apps, 2 vCPU and 4 GiB).
Cold start: 5.950s s.
