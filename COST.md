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
