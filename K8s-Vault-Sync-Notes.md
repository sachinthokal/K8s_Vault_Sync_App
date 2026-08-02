# K8s Vault Sync App 🔐

This repository demonstrates how to sync Azure Key Vault secrets with a Kubernetes application running in a KinD (Kubernetes in Docker) cluster using the Secrets Store CSI Driver.

---

## Step 1: Prepare Your Python Web Application and Dockerfile and Build App and Push to Container Registry

### Part A: Prepare App

* Create your Python web application (`app.py`).

### Part B: Write Dockerfile & Build App and Push to Registry

* Create the `Dockerfile`.
* Build the container image and load/push it to your container registry or local KinD cluster.

---

## Step 2: Azure Key Vault + Service Principal Setup

### Part A: Create Azure Key Vault and Create Secret in Azure Key Vault

1. **Key Vault Name**
2. **Secret Name**

### Part B: Service Principal (App Registration)

1. **App Registration** [ App Client ID, Directory Tenant ID ]
2. **Client Secret** [ Secret ]

**Example:**
s
* App Client ID = `3d9XXf24-XXXX-XXXX-XXXX-3XXXXd6a4825`
* Directory (tenant) ID = `341Xff14-XXXX-XXXX-XXXX-7eaXXXX68958`
* Client Secret = `9zg8Q~XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX.f`

### Part C: Give access of your Key Vault to your Service Principal (Role Assignment)

1. Go to **Key Vault**.
2. Go to **Access Control (IAM)**.
3. Click **+ Add** -> **Add role assignment**.
4. Select **Key Vault Secrets User** role and click **Next**.
5. Go to **Members** and click on **+ Select members**.
6. Search your registered app, select it, and click on **Review + assign**.

---

## Step 3: KinD Cluster + CSI Helm Driver Setup

### 1. Add Helm Repositories

```bash
helm repo add secrets-store-csi-driver [https://kubernetes-sigs.github.io/secrets-store-csi-driver/charts](https://kubernetes-sigs.github.io/secrets-store-csi-driver/charts)
helm repo add secrets-store-csi-driver-provider-azure [https://azure.github.io/secrets-store-csi-driver-provider-azure/charts](https://azure.github.io/secrets-store-csi-driver-provider-azure/charts)
helm repo update

```

### 2. Install Secrets Store CSI Driver and Azure Key Vault Provider

```bash
helm install csi-secrets-store-provider-azure secrets-store-csi-driver-provider-azure/csi-secrets-store-provider-azure --namespace kube-system

```

### 3. Check Installation (Verification)

```bash
kubectl get pods -n kube-system -l "app.kubernetes.io/name=secrets-store-csi-driver"
kubectl get pods -n kube-system -l "app=csi-secrets-store-provider-azure"

```

---

## Step 4: YAMLs Apply

1. **Create Secret file** to store secrets of App Registration [ Service Principal ] - `azure-creds-secret.yaml`
2. **Create Secret Provider Class file** to tell provider [ Azure ] which secret we want - `secret-provider-class.yaml`
3. **Create Volume and VolumeMount** in Deployment YAML file - `deployment.yaml`
4. **Apply YAML Files:**

```bash
kubectl apply -f azure-creds-secret.yaml
kubectl apply -f secret-provider-class.yaml
kubectl apply -f deployment.yaml

```

---

> 💡 **Note:** When a new password is updated in Azure Key Vault (AKV), restart your application to fetch the latest secret:
>
> ```bash
> kubectl rollout restart deployment/k8s-deployment -n k8s-app
> 
> ```