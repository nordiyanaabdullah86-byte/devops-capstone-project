# DevOps Capstone Project

![Build Status](https://github.com/nordiyanaabdullah86-byte/devops-capstone-project/actions/workflows/ci-build.yaml/badge.svg)

## Project Overview

This repository contains the **Accounts Microservice** developed as part of the IBM DevOps and Software Engineering Capstone Project. The service exposes a RESTful API built with Python and Flask to create, read, update, delete, and list customer accounts, complete with automated CI/CD pipelines, security headers, CORS policies, and containerized Kubernetes deployment.

## Architecture & Technologies

* **Backend Framework:** Python 3.9, Flask, Flask-SQLAlchemy
* **Security:** Flask-Talisman (HTTP security headers), Flask-Cors (CORS policies)
* **Testing & Code Quality:** `nosetests`, `coverage`, `flake8`, `pylint`
* **CI/CD Automation:** GitHub Actions (CI) & Tekton Pipelines (CD)
* **Containerization & Orchestration:** Docker, Kubernetes / OpenShift, Gunicorn

## REST API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
