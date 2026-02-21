# FastAPI with NGINX Reverse Proxy - Docker Template

This is a **reusable template** for setting up a **FastAPI** application behind an **NGINX reverse proxy** using Docker and Docker Compose.

---

![Banner](/images/fastapi_ingress.png)

## 📖 Table of Contents

- [🚀 Features](#-features)
- [📌 Prerequisites](#-prerequisites)
- [🧩 Template Usage](#-template-usage)
- [⚙️ Configuration](#-configuration)
- [📂 Project Structure](#-project-structure)
- [🛠️ Setup Instructions](#️-setup-instructions)
- [🌐 Accessing Swagger UI](#-accessing-swagger-ui)
- [🔎 Testing the Setup](#-testing-the-setup)
- [🗑️ Clean Up](#️-clean-up)

---

## 🚀 Features
- **FastAPI** backend running in a Docker container.
- **NGINX** as a reverse proxy to serve FastAPI.
- **Docker Compose** for easy deployment and management.
- **Swagger UI** for API documentation and testing.
- **Environment-based configuration** for easy customization.

## 📌 Prerequisites
- Docker & Docker Compose installed.
- Basic knowledge of FastAPI, NGINX, and Docker.

## 🧩 Template Usage

To use this template, click the **"Use this template"** button on GitHub or clone it:

```sh
git clone https://github.com/your-org/your-repo-name.git
cd your-repo-name
```

Then configure your environment (see Configuration section below).

## ⚙️ Configuration

Copy `.env.example` to `.env` and customize:

| Variable | Description | Default |
|----------|-------------|---------|
| `APP_NAME` | Name of your FastAPI application | `fastapi_app` |
| `APP_VERSION` | Version of your application | `1.0.0` |
| `APP_PORT` | Port for FastAPI | `8000` |
| `NGINX_NAME` | Name of nginx container | `nginx_proxy` |
| `NGINX_PORT` | Port for NGINX proxy | `80` |
| `NETWORK_NAME` | Docker network name | `my_network` |
| `SERVER_NAME` | NGINX server name | `localhost` |
| `APP_SERVICE_NAME` | Docker Compose service name for backend | `fastapi` |

## 📂 Project Structure
```
.
├── app/
│   ├── main.py           # FastAPI application
│   ├── requirements.txt  # Python dependencies
│   ├── Dockerfile        # App container definition
│   └── .dockerignore     # Docker ignore rules
├── nginx/
│   └── nginx.conf        # NGINX reverse proxy config
├── docker-compose.yml    # Docker Compose services
├── .env.example          # Environment variables template
└── README.md             # This file
```

## 🛠️ Setup Instructions

### Step 1: Configure Environment
```sh
cp .env.example .env
# Edit .env with your desired configuration
```

### Step 2: Build and Run the Containers
```sh
docker-compose up --build -d
```

### Step 3: Add Entry in `/etc/hosts` (optional)
Modify the `/etc/hosts` file to map localhost to a custom domain:
```sh
echo "127.0.0.1 myapp.local" | sudo tee -a /etc/hosts
```
Then update `SERVER_NAME` in `.env` to `myapp.local`.

---

## 🌐 Accessing Swagger UI
FastAPI provides interactive API documentation:
- Open your browser: `http://localhost/docs`
- For Redoc UI: `http://localhost/redoc`

## 🔎 Testing the Setup
```sh
curl http://localhost
```

## 🗑️ Clean Up
```sh
docker-compose down
```
To remove all images, volumes, and networks:
```sh
docker system prune -a
```

---

## 🚀 Next Steps
- Implement Authentication (JWT/OAuth2)
- Add Database Integration (PostgreSQL/MySQL/MongoDB)
- Add Logging & Monitoring (Prometheus/Grafana)
- Deploy to Cloud (AWS/Azure/DigitalOcean)
- Set up CI/CD with GitHub Actions

## 👨‍💻 Author
Customize this section for your project.

## 🙏 Thank You!
Happy coding! 🎉
