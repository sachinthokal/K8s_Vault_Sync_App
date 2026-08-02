# K8s Vault Sync App 🔐

A practical DevOps hands-on project demonstrating how to securely fetch secrets from **Azure Key Vault** into a **Kubernetes (KinD) Cluster** without hardcoding credentials, using the **Secrets Store CSI Driver**.

---

## 📌 Project Overview

In real-world cloud environments, storing database passwords or API keys inside code or Docker images is a bad practice. This project showcases a secure way to manage sensitive data:

1. Secrets are stored securely in **Azure Key Vault**.
2. **Secrets Store CSI Driver** fetches the secret at runtime using an Azure **Service Principal**.
3. Secrets are mounted directly as temporary files (`/mnt/secrets/db-password`) in the Kubernetes Pod.
4. A **Python Flask Web Application** reads the mounted file and displays the secret status on a live UI dashboard.

---

## 🏗️ Architecture & Workflow

```text
┌──────────────────┐             ┌────────────────────────┐             ┌─────────────────────┐
│  Azure Key Vault │ ◄────────── │ Secrets Store CSI      │ ──────────► │  Python Flask App   │
│  (db-password)   │  Auth via   │ Driver (Azure Provider)│  Mounts to  │     (Pod / UI)      │
└──────────────────┘  Service    └────────────────────────┘  /mnt/secrets                      │
                      Principal                                         └─────────────────────┘

```

---

## 📂 Project Structure

```text
K8s_Vault_Sync_App/
├── app.py                      # Flask Application Reading Secret File
├── templates/
│   └── index.html              # UI Dashboard for Secret Monitoring
├── Dockerfile                  # Containerization Configuration
├── requirements.txt            # Python Dependencies
├── azure-creds-secret.yaml     # Kubernetes Secret for Azure Service Principal
├── secret-provider-class.yaml # CSI Driver Config for Azure Key Vault
├── deployment.yaml             # K8s Deployment & Service Configuration
└── README.md                   # Project Documentation

```

---

## ⚙️ Prerequisites

Before getting started, make sure you have the following installed and set up:

* **Docker** installed
* **KinD (Kubernetes in Docker)** cluster up and running
* **kubectl** CLI configured
* **Helm 3** installed
* An active **Azure Subscription** with permissions to create Key Vault & Service Principal

---

## 🚀 Setup & Installation Guide

### Step 1: Prepare Your Python Web Application & Build Image

#### Part A: Prepare App

* Create your Python web application (`app.py`) and UI template (`templates/index.html`).

#### Part B: Write Dockerfile & Build Image

* Create the `Dockerfile`.
* Build the container image and load it into your KinD cluster:

```bash
docker build -t k8s-vault-sync-app:v1 .
kind load docker-image k8s-vault-sync-app:v1 --name <YOUR-KIND-CLUSTER-NAME>

```

---

### Step 2: Azure Key Vault + Service Principal Setup

#### Part A: Create Azure Key Vault

1. Create a Key Vault (e.g., `k8s-app-akv`).
2. Add a Secret inside Key Vault named `db-password`.

#### Part B: Service Principal (App Registration)

1. Go to **Azure Entra ID** -> **App registrations** -> Register a new app.
2. Generate a **Client Secret** under *Certificates & secrets*.
3. Note down the following values:

* **App Client ID**
* **Directory Tenant ID**
* **Client Secret Value**

#### Part C: Assign Role Permissions

1. Open your Key Vault -> Go to **Access Control (IAM)**.
2. Click **+ Add** -> **Add role assignment**.
3. Assign **Key Vault Secrets User** role to your Service Principal (App Registration).

---

### Step 3: KinD Cluster + CSI Helm Driver Setup

#### 1. Add Helm Repositories

```bash
helm repo add secrets-store-csi-driver [https://kubernetes-sigs.github.io/secrets-store-csi-driver/charts](https://kubernetes-sigs.github.io/secrets-store-csi-driver/charts)
helm repo add secrets-store-csi-driver-provider-azure [https://azure.github.io/secrets-store-csi-driver-provider-azure/charts](https://azure.github.io/secrets-store-csi-driver-provider-azure/charts)
helm repo update

```

#### 2. Install CSI Driver & Azure Provider

```bash
helm install csi-secrets-store-provider-azure secrets-store-csi-driver-provider-azure/csi-secrets-store-provider-azure --namespace kube-system

```

#### 3. Verify Installation

```bash
kubectl get pods -n kube-system -l "app.kubernetes.io/name=secrets-store-csi-driver"
kubectl get pods -n kube-system -l "app=csi-secrets-store-provider-azure"

```

---

### Step 4: Apply Kubernetes Manifests

1. Configure `azure-creds-secret.yaml` with your Azure Service Principal credentials.
2. Configure `secret-provider-class.yaml` with your Tenant ID and Key Vault name.
3. Apply all manifests to your cluster:

```bash
kubectl apply -f azure-creds-secret.yaml
kubectl apply -f secret-provider-class.yaml
kubectl apply -f deployment.yaml

```

#### Access the Application UI

Forward port to view the live dashboard:

```bash
kubectl port-forward svc/k8s-vault-sync-service 5000:5000

```

Open **`http://localhost:5000`** in your browser! 🚀

---

## 💡 Important Note on Secret Updates

When a new password/secret is updated in Azure Key Vault (AKV), restart the application deployment to force the CSI driver to fetch the updated secret:

```bash
kubectl rollout restart deployment/k8s-deployment -n k8s-app

```

## ☸️ Kubernetes Deployment Manifests

The Kubernetes deployment files and SecretProviderClass configurations for this project are maintained in a separate repository for GitOps best practices:

🔗 **Manifests Repository:** [Kubernetes_For_Devops/K8s_Vault_Sync_App](https://github.com/sachinthokal/Kubernetes_For_Devops/tree/main/K8s_Vault_Sync_App)

To deploy directly from that repository:

```bash
git clone [https://github.com/sachinthokal/Kubernetes_For_Devops.git](https://github.com/sachinthokal/Kubernetes_For_Devops.git)
cd Kubernetes_For_Devops/K8s_Vault_Sync_App
kubectl apply -f .
```

---
