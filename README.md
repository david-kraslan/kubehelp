# kubehelp

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![kubehelp](docs/logo_kubehelp.png)

**AI-powered Kubernetes log summarizer CLI** – instantly understand pod errors, resource issues, and common failures with actionable insights.

---

## ⚡ Features (v0.0.1 beta)

- 🤖 **AI-driven log summarization** using Ollama + Mistral 7B (runs locally, no data leaks)  
- 🐳 **Pod, database, service, and image detection** directly from logs  
- 📝 **Concise, actionable summaries** for k8s troubleshooting  
- ⚡ **Supports large logs** with optimized chunking for fast inference  
- 🌐 Fully **open-source** and easy to extend  

---

## 🚀 Why Use kubehelp

Kubernetes logs are often overwhelming and repetitive. `kubehelp` helps you:

- Quickly identify **root causes** of pod crashes or job failures  
- See **exact resource names** in summaries (pods, DBs, services, images)  
- Reduce time spent **manually reading logs**  
- Improve **cluster reliability** by surfacing actionable fixes  

---

## 📝 Prerequisites

Before installing and using `kubehelp`, ensure you have:

- **Python 3.11+** installed and in your PATH  
- **Ollama** installed locally ([https://ollama.com](https://ollama.com))  
- **Mistral 7B model** downloaded in Ollama  
- **kubectl** configured to access your Kubernetes cluster  
- Optional but recommended: **Minikube** for local testing  

---

## 💻 Installation

- git clone https://github.com/david-kraslan/kubehelp.git
- cd kubehelp
- pip install .

---

## 🛠️ Usage

**1. Summarize logs from a pod**
kubehelp --pod my-pod

**2. Summarize logs from a file**
kubehelp --file logs.txt

**3. View help**
kubehelp --help

---

## 🤝 Contributing

- Open issues for bugs or feature requests
- Submit pull requests with improvements
- Star the repo if you find it helpful ⭐ 



