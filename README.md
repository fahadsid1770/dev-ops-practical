# DevOps Engineer Assessment

An end-to-end DevOps project demonstrating application development,
containerization, continuous integration, continuous deployment,
infrastructure provisioning, Kubernetes orchestration and observability.

## Project Overview

The project uses a Python FastAPI web service to demonstrate the
software delivery lifecycle from source code to deployment on AWS EC2.

A separate local Kubernetes environment is used to demonstrate
container orchestration, horizontal autoscaling, rolling updates
and rollback.

## Technology Stack

| Category               | Technology                 |
| ---------------------- | -------------------------- |
| Application            | Python, FastAPI, Uvicorn   |
| Testing                | Pytest, pytest-cov         |
| Linting                | Ruff, Hadolint, ShellCheck |
| Containerization       | Docker, Docker Compose     |
| CI/CD                  | GitHub Actions             |
| Security Scanning      | Trivy                      |
| Container Registry     | Amazon ECR                 |
| Infrastructure         | Terraform, AWS EC2         |
| Kubernetes             | kind, kubectl, Kustomize   |
| Monitoring             | Prometheus, Grafana        |
| Logging                | Loki, Grafana Alloy        |
| Infrastructure Metrics | Node Exporter, cAdvisor    |
| Automation             | Bash                       |

## Implementation Status

- [ ] Application development
- [ ] Unit testing and code quality
- [ ] Containerization
- [ ] Linux automation
- [ ] Continuous integration
- [ ] AWS infrastructure provisioning
- [ ] Continuous deployment and rollback
- [ ] Kubernetes deployment
- [ ] Monitoring and logging
- [ ] Final documentation and verification

## Development Environment

The project is being developed on Apple Silicon using macOS
and Docker Desktop.

The container build pipeline will support both linux/amd64
and linux/arm64 architectures.

## AI Tool Usage

ChatGPT is being used for guided learning, implementation
assistance, troubleshooting and documentation throughout
this assessment.
