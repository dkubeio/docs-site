---
og:description: "Terms used across the DKubeX documentation, each with a short meaning and a link to the page that explains it."
myst:
  html_meta:
    description: "Terms used across the DKubeX documentation, each with a short meaning and a link to the page that explains it."
---

# Glossary

Terms used across these docs, in alphabetical order. Each entry links to the page that explains it in
full.

| Term | Meaning | See |
|---|---|---|
| Access request | A request from a user for access to an application they aren't assigned to. An administrator approves or dismisses it. | [Access Requests](../platform-guide/access-requests.md) |
| `Application` custom resource | The declarative Kubernetes resource each installed application is modeled as. The platform reconciles it into a Helm release, so you never run Helm by hand. | [Application Management](../platform-guide/application-management.md) |
| App rail | Where DKubeX shows the tiles of the applications you can open. An app you publish from your workspace with `d3x` appears there as its own tile. | [d3x CLI Reference](../reference/d3x-cli.md) |
| App Store | The page where users install applications, such as their Workspace. | [Workspace](../applications/workspace/index.md) |
| Browse Catalog | The admin console tab (under **Applications**) that lists the applications an administrator can install. | [Application Management](../platform-guide/application-management.md) |
| Cluster ID | The identifier of your cluster. A license is bound to one cluster, so DKube needs it to issue a license. | [Licensing](../platform-guide/licensing.md#get-your-cluster-id) |
| Cluster operator | A person with direct access to the cluster (`kubectl`), who reads logs, manages secrets, and sets firewall and network access rules. Not the same as the platform administrator, who works in the admin console. | [Security](../platform-guide/security.md#who-can-do-what) |
| CRD | A Kubernetes custom resource definition. DKubeX uses the `Application` CRD for applications; ModelStudio deploys LLMs as KubeAI `Model` CRDs and ML models as KServe `InferenceService` CRDs. | [Application Management](../platform-guide/application-management.md), [ModelStudio › Deploying models](../applications/modelstudio/deploying-models.md) |
| `d3x` | The DKubeX command-line tool that comes with every workspace. It publishes an app you built in your workspace as a tile in the DKubeX app rail. | [d3x CLI Reference](../reference/d3x-cli.md) |
| Deployer | The component that serves an LLM deployed from ModelStudio, chosen in the deploy form: **KubeAI** (CPU or GPU, all engines) or **NVIDIA Dynamo** (vLLM). | [ModelStudio › Deploying models](../applications/modelstudio/deploying-models.md#the-llm-deploy-form) |
| `dkubex-installer` | The Helm chart that installs DKubeX. Its values are listed in the Helm Values Reference. | [Helm Values Reference](../reference/helm-values.md) |
| `DynamoGraphDeployment` | The Kubernetes resource an NVIDIA Dynamo deployment creates in ModelStudio, the way a KubeAI deployment creates a `Model` CRD. | [ModelStudio › Deploying models](../applications/modelstudio/deploying-models.md#nvidia-dynamo) |
| GGUF | A quantized model format. The Ollama engine runs GGUF models, so a model can be deployed without a GPU. | [Deploying a Model on CPU](../tutorials/end-to-end-workflows/model-management/deploying-a-model-on-cpu.md) |
| Guardrail | An automatic safety filter in SecureLLM that inspects AI requests and responses before they reach the AI or your users. | [SecureLLM › Admin features](../applications/securellm/admin-features.md#guardrails) |
| HAMi | The GPU sharing component (scheduler and device plugin) installed with DKubeX. It lets several models share one GPU through ModelStudio's **GPU Memory (GiB)** setting. | [Helm Values Reference](../reference/helm-values.md), [ModelStudio › Deploying models](../applications/modelstudio/deploying-models.md) |
| Image Generation | A ModelStudio model type that generates images. It needs a GPU; the Playground and the API get images through chat completions. | [ModelStudio › Deploying models](../applications/modelstudio/deploying-models.md#image-generation-models) |
| KServe | The serving layer for classic machine-learning models (for example sklearn, XGBoost, PyTorch), deployed from an MLflow registry or HuggingFace. | [Architecture & Specifications](architecture-and-specifications.md), [ModelStudio](../applications/modelstudio/index.md) |
| KubeAI | The serving layer for large language models and embedding models. | [Architecture & Specifications](architecture-and-specifications.md), [ModelStudio](../applications/modelstudio/index.md) |
| License, seat | DKubeX applications are gated by seat-based licenses. A license is issued for one cluster and grants a number of seats per application: one seat per user, per application. | [Licensing](../platform-guide/licensing.md) |
| Model cache | A ModelStudio setting that gives each deployer one shared cache disk, so a model is downloaded once and doesn't re-download on scale-up or redeploy. | [ModelStudio › Getting started](../applications/modelstudio/getting-started.md#settings) |
| NGC API key | An NVIDIA NGC Personal API Key, added in ModelStudio **Settings** as your **NVIDIA NIM** token, needed to deploy NIM models. | [ModelStudio › Deploying models](../applications/modelstudio/deploying-models.md) |
| NIM | NVIDIA NIM models: registered from the NVIDIA NGC catalog and deployed in-cluster on GPU nodes. | [ModelStudio › Deploying models](../applications/modelstudio/deploying-models.md) |
| NVIDIA Dynamo | One of the two deployers for LLMs in ModelStudio, next to KubeAI; it serves models with vLLM. | [ModelStudio › Deploying models](../applications/modelstudio/deploying-models.md#the-llm-deploy-form) |
| OAuth2 Proxy | The authentication layer you turn on under **Config → Auth & Certs** to sign users in through GitHub or OIDC, giving single sign-on across every application. | [Configuration](../platform-guide/configuration.md#configure-authentication-oauth2) |
| Ollama | The inference engine for CPU deployments; it runs GGUF models. | [Deploying a Model on CPU](../tutorials/end-to-end-workflows/model-management/deploying-a-model-on-cpu.md) |
| PAT | A GitHub personal access token. The install command asks for one with access to the DKubeX repository (`REGISTRY_TOKEN`), and publishing an app to the App Store uses a classic personal access token. | [Installation](../install/installation.md), [Publishing an app](../tutorials/coding-agents/building-and-hosting-an-app-in-dkubex-workspace-with-a-coding-agent.md) |
| Placeholder | A value in angle brackets in a command, such as `<admin_email>` or `<rwx_storage_class>`. Replace it with your own value before you run the command. | [Installation](../install/installation.md) |
| `pre_call` / `post_call` | A guardrail's mode in SecureLLM: a `pre_call` guardrail inspects the request before it reaches the model; a `post_call` guardrail inspects the model's response. | [SecureLLM › Admin features](../applications/securellm/admin-features.md#guardrails) |
| Resource profile | A named resource configuration (CPU, memory, GPU) in ModelStudio that you load into the deploy forms: either your own custom profile or a read-only bundled KubeAI profile managed by the administrator. A GPU deployment requests its GPUs through the resource profile you select. | [ModelStudio › Getting started](../applications/modelstudio/getting-started.md#resource-profiles), [Deploying a Model on GPU](../tutorials/end-to-end-workflows/model-management/deploying-a-model-on-gpu.md) |
| RWX (`ReadWriteMany`) | A storage access mode that lets user workspaces and apps share volumes across pods and nodes, which a `ReadWriteOnce` class cannot do. DKubeX needs RWX storage, from an external NFS server or a StorageClass that supports it. | [Installation › Production recommendations](../install/installation.md#production-recommendations) |
| Scaled-to-zero | A ModelStudio status: the model has no running replica. A KubeAI model with a minimum replica count of `0` shows it; an NVIDIA Dynamo model stays stopped until someone scales it up. | [ModelStudio › Deploying models](../applications/modelstudio/deploying-models.md#llm-deployment-lifecycle) |
| SecureLLM | Your organization's secure gateway to AI: every AI request goes through one central hub your team controls, for consistent access, cost tracking and safety guardrails. | [SecureLLM](../applications/securellm/index.md) |
| Single sign-on (SSO) | Signing in once with your organization's existing credentials to use every DKubeX application, with no separate account or password. | [Quickstart](quickstart.md), [Architecture & Specifications](architecture-and-specifications.md) |
| Speech to Text | A ModelStudio model type that transcribes audio, served by the FasterWhisper engine with Whisper models in CTranslate2 format. | [ModelStudio › Deploying models](../applications/modelstudio/deploying-models.md#speech-to-text-models) |
| Toleration | A resource profile setting that lets a model's pods run on tainted nodes, which an administrator reserves for some workloads, such as dedicated GPU nodes. | [ModelStudio › Getting started](../applications/modelstudio/getting-started.md#resource-profiles) |
| User policy | A per-user restriction in SecureLLM on which providers and models a user can call, with an optional spend limit. Set on the **User Restrictions** page, opened from the **User Policies** menu item. | [SecureLLM › Admin features](../applications/securellm/admin-features.md#user-policies) |
| Vision | A ModelStudio model type that answers questions about images and text together. The model itself must support vision. | [ModelStudio › Deploying models](../applications/modelstudio/deploying-models.md#vision-models) |
| vLLM | The inference engine for GPU deployments. | [Deploying a Model on GPU](../tutorials/end-to-end-workflows/model-management/deploying-a-model-on-gpu.md) |
| Workspace | Your personal, on-demand development environment in the cluster, installed from the App Store, with JupyterLab, VS Code, a terminal, a file browser and AI coding agents. | [Workspace](../applications/workspace/index.md) |
