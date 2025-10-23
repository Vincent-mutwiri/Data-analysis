# 🚀 Deployment Guide - Needs Assessment Dashboard

## Overview

This guide covers multiple deployment options for your Streamlit dashboard.

---

## ✅ **Option 1: Streamlit Community Cloud (Recommended - FREE)**

**Best for**: Quick deployment, free hosting, automatic updates

### Prerequisites
- GitHub account
- Your code in a GitHub repository

### Step-by-Step Deployment

#### 1. Prepare Your Repository

```bash
cd "/home/vincent/Desktop/Projects/Excel 3"

# Initialize git
git init

# Create .gitignore
cat > .gitignore << 'EOF'
venv/
__pycache__/
*.pyc
.streamlit/
*.log
.DS_Store
EOF

# Add all files
git add .
git commit -m "Initial commit: Needs Assessment Dashboard"
```

#### 2. Push to GitHub

```bash
# Create a new repository on GitHub (https://github.com/new)
# Name it: needs-assessment-dashboard

# Add remote and push
git remote add origin https://github.com/YOUR_USERNAME/needs-assessment-dashboard.git
git branch -M main
git push -u origin main
```

#### 3. Deploy on Streamlit Cloud

1. Go to **https://share.streamlit.io/**
2. Click **"Sign in with GitHub"**
3. Click **"New app"**
4. Fill in:
   - **Repository**: `YOUR_USERNAME/needs-assessment-dashboard`
   - **Branch**: `main`
   - **Main file path**: `app.py`
5. Click **"Deploy!"**

#### 4. Access Your Dashboard

Your app will be live at:
```
https://YOUR_USERNAME-needs-assessment-dashboard.streamlit.app
```

**Deployment time**: 2-5 minutes

### Updating Your Dashboard

```bash
# Make changes to your code
git add .
git commit -m "Update dashboard"
git push

# Streamlit Cloud will automatically redeploy!
```

### Advantages
✅ **Free** hosting
✅ **Automatic** deployments on git push
✅ **HTTPS** enabled by default
✅ **No server** management
✅ **Easy** sharing with URL

---

## ☁️ **Option 2: AWS EC2 Deployment**

**Best for**: Full control, custom domain, integration with AWS services

### Prerequisites
- AWS account
- EC2 instance (t2.micro or larger)
- Security group with port 8501 open

### Step-by-Step Deployment

#### 1. Launch EC2 Instance

```bash
# Launch Ubuntu 22.04 LTS instance
# Instance type: t2.small (recommended) or t2.micro (minimum)
# Storage: 20GB
# Security Group: Allow ports 22 (SSH) and 8501 (Streamlit)
```

#### 2. Connect to EC2

```bash
ssh -i your-key.pem ubuntu@YOUR_EC2_PUBLIC_IP
```

#### 3. Install Dependencies

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and tools
sudo apt install python3-pip python3-venv git -y

# Install nginx (optional, for reverse proxy)
sudo apt install nginx -y
```

#### 4. Clone and Setup Application

```bash
# Clone your repository
git clone https://github.com/YOUR_USERNAME/needs-assessment-dashboard.git
cd needs-assessment-dashboard

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 5. Run with Systemd (Production)

Create a systemd service file:

```bash
sudo nano /etc/systemd/system/streamlit-dashboard.service
```

Add this content:

```ini
[Unit]
Description=Streamlit Needs Assessment Dashboard
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/needs-assessment-dashboard
Environment="PATH=/home/ubuntu/needs-assessment-dashboard/venv/bin"
ExecStart=/home/ubuntu/needs-assessment-dashboard/venv/bin/streamlit run app.py --server.port 8501 --server.address 0.0.0.0
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start the service:

```bash
sudo systemctl daemon-reload
sudo systemctl enable streamlit-dashboard
sudo systemctl start streamlit-dashboard

# Check status
sudo systemctl status streamlit-dashboard
```

#### 6. Access Your Dashboard

```
http://YOUR_EC2_PUBLIC_IP:8501
```

### Optional: Setup Nginx Reverse Proxy

```bash
sudo nano /etc/nginx/sites-available/streamlit
```

Add:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Enable and restart:

```bash
sudo ln -s /etc/nginx/sites-available/streamlit /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

Now access at: `http://your-domain.com`

### Advantages
✅ **Full control** over infrastructure
✅ **Custom domain** support
✅ **Integration** with AWS services
✅ **Scalable** (can upgrade instance)
✅ **Private** deployment option

---

## 🐳 **Option 3: Docker Deployment**

**Best for**: Containerized deployment, any cloud provider, easy scaling

### Prerequisites
- Docker installed
- Docker Compose (optional)

### Step-by-Step Deployment

#### 1. Build Docker Image

```bash
cd "/home/vincent/Desktop/Projects/Excel 3"

# Build the image
docker build -t needs-assessment-dashboard .

# Run the container
docker run -d -p 8501:8501 --name dashboard needs-assessment-dashboard
```

#### 2. Using Docker Compose (Recommended)

```bash
# Start the dashboard
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the dashboard
docker-compose down
```

#### 3. Access Your Dashboard

```
http://localhost:8501
```

### Deploy to AWS ECS (Elastic Container Service)

```bash
# 1. Push to Amazon ECR
aws ecr create-repository --repository-name needs-assessment-dashboard

# 2. Tag and push image
docker tag needs-assessment-dashboard:latest YOUR_AWS_ACCOUNT.dkr.ecr.REGION.amazonaws.com/needs-assessment-dashboard:latest
docker push YOUR_AWS_ACCOUNT.dkr.ecr.REGION.amazonaws.com/needs-assessment-dashboard:latest

# 3. Create ECS task definition and service (via AWS Console or CLI)
```

### Advantages
✅ **Portable** across cloud providers
✅ **Consistent** environment
✅ **Easy scaling** with orchestration
✅ **Version control** for deployments
✅ **Isolated** dependencies

---

## 🌐 **Option 4: Heroku Deployment**

**Best for**: Simple deployment, automatic scaling

### Prerequisites
- Heroku account
- Heroku CLI installed

### Step-by-Step Deployment

#### 1. Create Heroku Files

Create `setup.sh`:
```bash
mkdir -p ~/.streamlit/

echo "\
[general]\n\
email = \"your-email@example.com\"\n\
" > ~/.streamlit/credentials.toml

echo "\
[server]\n\
headless = true\n\
enableCORS=false\n\
port = $PORT\n\
" > ~/.streamlit/config.toml
```

Create `Procfile`:
```
web: sh setup.sh && streamlit run app.py
```

#### 2. Deploy to Heroku

```bash
# Login to Heroku
heroku login

# Create app
heroku create needs-assessment-dashboard

# Deploy
git push heroku main

# Open app
heroku open
```

### Advantages
✅ **Simple** deployment
✅ **Automatic** SSL
✅ **Built-in** monitoring
✅ **Easy** scaling

---

## 📊 **Option 5: Local Network Deployment**

**Best for**: Internal use, company intranet

### Step-by-Step

```bash
cd "/home/vincent/Desktop/Projects/Excel 3"

# Run on all network interfaces
./venv/bin/streamlit run app.py --server.address 0.0.0.0 --server.port 8501
```

Access from any device on your network:
```
http://YOUR_LOCAL_IP:8501
```

Find your IP:
```bash
# Linux/Mac
ip addr show | grep inet

# Or
hostname -I
```

### Advantages
✅ **No internet** required
✅ **Fast** access
✅ **Secure** (internal only)
✅ **Free**

---

## 🔒 **Security Considerations**

### For Public Deployments

1. **Add Authentication**:

Create `.streamlit/config.toml`:
```toml
[server]
enableCORS = false
enableXsrfProtection = true

[browser]
gatherUsageStats = false
```

2. **Environment Variables** (for sensitive data):

```python
import os
import streamlit as st

# Use secrets
api_key = st.secrets["api_key"]
```

Create `.streamlit/secrets.toml`:
```toml
api_key = "your-secret-key"
```

3. **HTTPS**: Always use HTTPS for production
   - Streamlit Cloud: Automatic
   - AWS: Use Load Balancer or Nginx with Let's Encrypt
   - Heroku: Automatic

4. **Rate Limiting**: Implement if needed
5. **Data Privacy**: Ensure CSV doesn't contain sensitive information

---

## 📈 **Monitoring & Maintenance**

### Streamlit Cloud
- Built-in logs and metrics
- Automatic health checks
- Email notifications

### AWS EC2
```bash
# View logs
sudo journalctl -u streamlit-dashboard -f

# Restart service
sudo systemctl restart streamlit-dashboard

# Check resource usage
htop
```

### Docker
```bash
# View logs
docker logs -f dashboard

# Restart container
docker restart dashboard

# Resource usage
docker stats dashboard
```

---

## 🎯 **Recommended Deployment Path**

### For Quick Demo/Testing
→ **Streamlit Community Cloud** (5 minutes setup)

### For Production Use
→ **AWS EC2 with Nginx** (Full control, custom domain)

### For Enterprise/Scale
→ **Docker on AWS ECS** (Containerized, scalable)

### For Internal Use Only
→ **Local Network** (Simple, secure)

---

## 🚀 **Quick Deployment Commands**

### Streamlit Cloud (Fastest)
```bash
git init
git add .
git commit -m "Deploy dashboard"
git remote add origin https://github.com/YOUR_USERNAME/needs-assessment-dashboard.git
git push -u origin main
# Then deploy via https://share.streamlit.io/
```

### AWS EC2 (Production)
```bash
# On EC2 instance
git clone YOUR_REPO
cd needs-assessment-dashboard
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py --server.address 0.0.0.0
```

### Docker (Containerized)
```bash
docker-compose up -d
```

---

## 📞 **Support & Troubleshooting**

### Common Issues

**Port already in use**:
```bash
# Kill process on port 8501
sudo lsof -ti:8501 | xargs kill -9
```

**Permission denied**:
```bash
# Fix file permissions
chmod +x setup.sh
```

**Module not found**:
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

**Out of memory**:
- Upgrade instance size (AWS)
- Optimize data processing
- Add caching with `@st.cache_data`

---

## ✅ **Deployment Checklist**

- [ ] Code pushed to GitHub
- [ ] Dependencies listed in requirements.txt
- [ ] CSV file included in repository
- [ ] .gitignore configured
- [ ] Security settings reviewed
- [ ] Deployment method chosen
- [ ] Domain/URL configured (if applicable)
- [ ] SSL/HTTPS enabled (for production)
- [ ] Monitoring setup
- [ ] Backup strategy in place

---

**Need help?** Check the specific deployment option above or contact support.

**Recommended**: Start with **Streamlit Community Cloud** for the easiest deployment!
