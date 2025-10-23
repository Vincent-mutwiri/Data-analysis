#!/bin/bash

# Deployment Script for Needs Assessment Dashboard
# This script helps you deploy to different platforms

echo "🚀 Needs Assessment Dashboard - Deployment Helper"
echo "=================================================="
echo ""
echo "Choose your deployment option:"
echo ""
echo "1) Streamlit Community Cloud (Recommended - FREE)"
echo "2) AWS EC2"
echo "3) Docker (Local)"
echo "4) Heroku"
echo "5) Local Network"
echo ""
read -p "Enter your choice (1-5): " choice

case $choice in
    1)
        echo ""
        echo "📦 Preparing for Streamlit Cloud deployment..."
        echo ""
        
        # Check if git is initialized
        if [ ! -d .git ]; then
            echo "Initializing git repository..."
            git init
        fi
        
        # Create .gitignore if it doesn't exist
        if [ ! -f .gitignore ]; then
            echo "Creating .gitignore..."
            cat > .gitignore << 'EOF'
venv/
__pycache__/
*.pyc
.streamlit/
*.log
.DS_Store
EOF
        fi
        
        echo ""
        echo "✅ Repository prepared!"
        echo ""
        echo "Next steps:"
        echo "1. Create a new repository on GitHub: https://github.com/new"
        echo "2. Run these commands:"
        echo ""
        echo "   git add ."
        echo "   git commit -m 'Initial commit: Needs Assessment Dashboard'"
        echo "   git remote add origin https://github.com/YOUR_USERNAME/needs-assessment-dashboard.git"
        echo "   git branch -M main"
        echo "   git push -u origin main"
        echo ""
        echo "3. Go to https://share.streamlit.io/"
        echo "4. Click 'New app' and select your repository"
        echo "5. Set main file to: app.py"
        echo "6. Click Deploy!"
        echo ""
        ;;
        
    2)
        echo ""
        echo "☁️ AWS EC2 Deployment Instructions"
        echo ""
        echo "1. Launch an EC2 instance (Ubuntu 22.04)"
        echo "2. Open port 8501 in Security Group"
        echo "3. SSH into your instance"
        echo "4. Run these commands:"
        echo ""
        echo "   sudo apt update && sudo apt install python3-pip python3-venv git -y"
        echo "   git clone YOUR_REPO_URL"
        echo "   cd needs-assessment-dashboard"
        echo "   python3 -m venv venv"
        echo "   source venv/bin/activate"
        echo "   pip install -r requirements.txt"
        echo "   streamlit run app.py --server.address 0.0.0.0 --server.port 8501"
        echo ""
        echo "5. Access at: http://YOUR_EC2_IP:8501"
        echo ""
        echo "For production setup with systemd, see DEPLOYMENT_GUIDE.md"
        echo ""
        ;;
        
    3)
        echo ""
        echo "🐳 Building and running Docker container..."
        echo ""
        
        # Check if Docker is installed
        if ! command -v docker &> /dev/null; then
            echo "❌ Docker is not installed. Please install Docker first."
            echo "Visit: https://docs.docker.com/get-docker/"
            exit 1
        fi
        
        # Build the image
        echo "Building Docker image..."
        docker build -t needs-assessment-dashboard .
        
        if [ $? -eq 0 ]; then
            echo ""
            echo "✅ Image built successfully!"
            echo ""
            echo "Starting container..."
            docker run -d -p 8501:8501 --name dashboard needs-assessment-dashboard
            
            if [ $? -eq 0 ]; then
                echo ""
                echo "✅ Dashboard is running!"
                echo "Access at: http://localhost:8501"
                echo ""
                echo "Useful commands:"
                echo "  docker logs -f dashboard          # View logs"
                echo "  docker stop dashboard             # Stop container"
                echo "  docker start dashboard            # Start container"
                echo "  docker rm dashboard               # Remove container"
            else
                echo "❌ Failed to start container"
            fi
        else
            echo "❌ Failed to build Docker image"
        fi
        ;;
        
    4)
        echo ""
        echo "🎈 Heroku Deployment Instructions"
        echo ""
        
        # Check if Heroku CLI is installed
        if ! command -v heroku &> /dev/null; then
            echo "❌ Heroku CLI is not installed."
            echo "Install from: https://devcenter.heroku.com/articles/heroku-cli"
            echo ""
        fi
        
        echo "Run these commands:"
        echo ""
        echo "   heroku login"
        echo "   heroku create needs-assessment-dashboard"
        echo "   git push heroku main"
        echo "   heroku open"
        echo ""
        ;;
        
    5)
        echo ""
        echo "🏠 Starting dashboard on local network..."
        echo ""
        
        # Get local IP
        LOCAL_IP=$(hostname -I | awk '{print $1}')
        
        echo "Dashboard will be accessible from any device on your network"
        echo ""
        echo "Starting Streamlit..."
        echo ""
        
        ./venv/bin/streamlit run app.py --server.address 0.0.0.0 --server.port 8501
        
        echo ""
        echo "Access from:"
        echo "  This computer: http://localhost:8501"
        echo "  Other devices: http://$LOCAL_IP:8501"
        echo ""
        ;;
        
    *)
        echo ""
        echo "❌ Invalid choice. Please run the script again and choose 1-5."
        echo ""
        exit 1
        ;;
esac
