# 🚀 Quick Deployment Guide

## Fastest Way to Deploy (5 Minutes)

### **Streamlit Community Cloud** ⭐ RECOMMENDED

```bash
# 1. Run the deployment helper
./deploy.sh

# Choose option 1 (Streamlit Cloud)

# 2. Follow the prompts to push to GitHub

# 3. Deploy at https://share.streamlit.io/
```

**Result**: Your dashboard will be live at a public URL in ~3 minutes!

---

## All Deployment Options

| Method | Time | Cost | Best For |
|--------|------|------|----------|
| **Streamlit Cloud** | 5 min | FREE | Quick sharing, demos |
| **AWS EC2** | 15 min | ~$10/mo | Production, custom domain |
| **Docker** | 10 min | Varies | Any cloud, portability |
| **Heroku** | 10 min | FREE tier | Simple deployment |
| **Local Network** | 1 min | FREE | Internal use only |

---

## Option 1: Streamlit Cloud (Easiest)

```bash
# Initialize and push to GitHub
git init
git add .
git commit -m "Deploy dashboard"

# Create repo on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/needs-assessment-dashboard.git
git push -u origin main

# Go to https://share.streamlit.io/ and deploy!
```

**Live URL**: `https://YOUR_USERNAME-needs-assessment-dashboard.streamlit.app`

---

## Option 2: AWS EC2 (Production)

```bash
# On your EC2 instance:
sudo apt update && sudo apt install python3-pip python3-venv git -y
git clone YOUR_REPO
cd needs-assessment-dashboard
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py --server.address 0.0.0.0
```

**Access**: `http://YOUR_EC2_IP:8501`

---

## Option 3: Docker (Containerized)

```bash
# Build and run
docker-compose up -d

# Or manually:
docker build -t needs-assessment-dashboard .
docker run -d -p 8501:8501 needs-assessment-dashboard
```

**Access**: `http://localhost:8501`

---

## Option 4: Local Network (Instant)

```bash
# Run on your network
./venv/bin/streamlit run app.py --server.address 0.0.0.0

# Access from any device on your network
# http://YOUR_LOCAL_IP:8501
```

---

## 🎯 Which Should You Choose?

### For Sharing with Stakeholders
→ **Streamlit Cloud** (public URL, no maintenance)

### For Production Deployment
→ **AWS EC2** (full control, custom domain)

### For Development/Testing
→ **Local Network** (fast, secure)

### For Scalability
→ **Docker on AWS ECS** (containerized, auto-scaling)

---

## 📦 What's Included

All deployment files are ready:
- ✅ `Dockerfile` - Docker configuration
- ✅ `docker-compose.yml` - Docker Compose setup
- ✅ `Procfile` - Heroku configuration
- ✅ `setup.sh` - Heroku setup script
- ✅ `deploy.sh` - Interactive deployment helper
- ✅ `DEPLOYMENT_GUIDE.md` - Detailed instructions

---

## 🚀 Deploy Now!

### Interactive Helper (Recommended)
```bash
./deploy.sh
```

### Manual Deployment
See `DEPLOYMENT_GUIDE.md` for detailed instructions

---

## 🔒 Security Notes

For public deployments:
1. Review CSV data for sensitive information
2. Consider adding authentication
3. Use HTTPS (automatic with Streamlit Cloud)
4. Set up monitoring

---

## 📞 Need Help?

- **Detailed Guide**: See `DEPLOYMENT_GUIDE.md`
- **Streamlit Docs**: https://docs.streamlit.io/streamlit-community-cloud
- **Docker Docs**: https://docs.docker.com/
- **AWS Docs**: https://docs.aws.amazon.com/

---

**Ready to deploy? Run `./deploy.sh` and choose your option!**
