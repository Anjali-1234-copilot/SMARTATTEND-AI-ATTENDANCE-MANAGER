# 🚀 SmartAttend Deployment Guide

Complete guide for deploying SmartAttend to production.

## 📋 Pre-Deployment Checklist

- [ ] All features tested locally
- [ ] Dependencies updated
- [ ] Environment variables configured
- [ ] Database backup created
- [ ] Documentation reviewed
- [ ] Security settings verified
- [ ] Performance optimized

## 🖥️ Desktop Application Deployment

### Option 1: Python Script Distribution

**For Users with Python Installed:**

1. **Package the application**
```bash
zip -r smartattend-desktop.zip \
  attendance.py \
  takeImage.py \
  trainImage.py \
  automaticAttedance.py \
  show_attendance.py \
  config.py \
  utils.py \
  requirements.txt \
  haarcascade_frontalface_default.xml \
  UI_Image/ \
  README.md
```

2. **Distribution instructions**
```
1. Extract ZIP file
2. Install Python 3.9+
3. Run: pip install -r requirements.txt
4. Run: python attendance.py
```

### Option 2: Executable (PyInstaller)

**Create standalone executable:**

1. **Install PyInstaller**
```bash
pip install pyinstaller
```

2. **Create executable**
```bash
pyinstaller --onefile --windowed \
  --add-data "haarcascade_frontalface_default.xml:." \
  --add-data "UI_Image:UI_Image" \
  --icon=AMS.ico \
  --name SmartAttend \
  attendance.py
```

3. **Test executable**
```bash
cd dist
./SmartAttend  # Linux/Mac
SmartAttend.exe  # Windows
```

4. **Package for distribution**
```bash
# Include required folders
cp -r TrainingImage dist/
cp -r StudentDetails dist/
cp -r Attendance dist/
cp README.md dist/
zip -r SmartAttend-v2.0-Windows.zip dist/
```

## 🌐 Web Application Deployment

### Backend Deployment

#### Option 1: Heroku

1. **Create Procfile**
```bash
echo "web: cd backend && gunicorn app:app" > Procfile
```

2. **Add gunicorn to requirements**
```bash
echo "gunicorn>=20.1.0" >> backend/requirements.txt
```

3. **Deploy**
```bash
heroku create smartattend-api
heroku config:set MONGODB_URI=your_mongodb_uri
git push heroku main
```

#### Option 2: AWS EC2

1. **Launch EC2 instance** (Ubuntu 22.04)

2. **SSH into instance**
```bash
ssh -i your-key.pem ubuntu@your-instance-ip
```

3. **Install dependencies**
```bash
sudo apt update
sudo apt install python3-pip python3-venv nginx
```

4. **Clone repository**
```bash
git clone https://github.com/yourusername/smartattend.git
cd smartattend/backend
```

5. **Setup virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

6. **Create systemd service**
```bash
sudo nano /etc/systemd/system/smartattend.service
```

```ini
[Unit]
Description=SmartAttend Backend
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/smartattend/backend
Environment="PATH=/home/ubuntu/smartattend/backend/venv/bin"
ExecStart=/home/ubuntu/smartattend/backend/venv/bin/gunicorn -w 4 -b 0.0.0.0:5000 app:app

[Install]
WantedBy=multi-user.target
```

7. **Start service**
```bash
sudo systemctl start smartattend
sudo systemctl enable smartattend
```

8. **Configure Nginx**
```bash
sudo nano /etc/nginx/sites-available/smartattend
```

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

```bash
sudo ln -s /etc/nginx/sites-available/smartattend /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### Option 3: DigitalOcean App Platform

1. **Create app.yaml**
```yaml
name: smartattend-backend
services:
- name: api
  github:
    repo: yourusername/smartattend
    branch: main
    deploy_on_push: true
  source_dir: /backend
  run_command: gunicorn app:app
  environment_slug: python
  envs:
  - key: MONGODB_URI
    value: ${MONGODB_URI}
  - key: DATABASE_NAME
    value: smartattend_db
```

2. **Deploy**
```bash
doctl apps create --spec app.yaml
```

### Frontend Deployment

#### Option 1: Vercel (Recommended)

1. **Install Vercel CLI**
```bash
npm install -g vercel
```

2. **Deploy**
```bash
cd frontend
vercel
```

3. **Set environment variables**
```bash
vercel env add NEXT_PUBLIC_API_URL production
# Enter your backend URL
```

4. **Production deployment**
```bash
vercel --prod
```

#### Option 2: Netlify

1. **Create netlify.toml**
```toml
[build]
  command = "npm run build"
  publish = ".next"

[[redirects]]
  from = "/api/*"
  to = "https://your-backend-url.com/api/:splat"
  status = 200
```

2. **Deploy**
```bash
cd frontend
npm install -g netlify-cli
netlify deploy --prod
```

#### Option 3: AWS S3 + CloudFront

1. **Build application**
```bash
cd frontend
npm run build
npm run export
```

2. **Upload to S3**
```bash
aws s3 sync out/ s3://your-bucket-name --delete
```

3. **Configure CloudFront**
- Create distribution
- Point to S3 bucket
- Configure custom domain

## 🗄️ Database Deployment

### MongoDB Atlas (Recommended)

1. **Create cluster** at [mongodb.com/cloud/atlas](https://www.mongodb.com/cloud/atlas)

2. **Configure network access**
   - Add IP addresses
   - Or allow from anywhere (0.0.0.0/0)

3. **Create database user**
   - Username and password
   - Read/Write permissions

4. **Get connection string**
```
mongodb+srv://username:password@cluster.mongodb.net/smartattend?retryWrites=true&w=majority
```

5. **Update environment variables**
```bash
# Backend
MONGODB_URI=your_connection_string
```

### Self-Hosted MongoDB

1. **Install MongoDB on server**
```bash
wget -qO - https://www.mongodb.org/static/pgp/server-5.0.asc | sudo apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/5.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-5.0.list
sudo apt update
sudo apt install -y mongodb-org
```

2. **Start MongoDB**
```bash
sudo systemctl start mongod
sudo systemctl enable mongod
```

3. **Configure authentication**
```bash
mongo
use admin
db.createUser({
  user: "smartattend",
  pwd: "secure_password",
  roles: ["readWriteAnyDatabase"]
})
```

4. **Enable authentication**
```bash
sudo nano /etc/mongod.conf
```

```yaml
security:
  authorization: enabled
```

```bash
sudo systemctl restart mongod
```

## 🔐 Security Considerations

### Environment Variables
- Never commit .env files
- Use secure password generation
- Rotate credentials regularly
- Use different credentials for production

### API Security
```python
# backend/app.py
from flask_limiter import Limiter

limiter = Limiter(
    app,
    key_func=lambda: request.remote_addr,
    default_limits=["200 per day", "50 per hour"]
)
```

### HTTPS/SSL
- Use Let's Encrypt for free SSL
- Configure Nginx with SSL
- Redirect HTTP to HTTPS

### Database Security
- Enable authentication
- Use strong passwords
- Restrict network access
- Regular backups

## 📊 Monitoring & Logging

### Application Monitoring

1. **Setup logging**
```python
# backend/app.py
import logging
from logging.handlers import RotatingFileHandler

handler = RotatingFileHandler('logs/app.log', maxBytes=10000000, backupCount=5)
handler.setLevel(logging.INFO)
app.logger.addHandler(handler)
```

2. **Use monitoring service**
- Sentry for error tracking
- New Relic for performance
- DataDog for infrastructure

### Health Checks

```bash
# Check backend
curl https://your-api.com/health

# Check frontend
curl https://your-app.com

# Check database
mongo --eval "db.adminCommand('ping')"
```

## 🔄 CI/CD Pipeline

### GitHub Actions

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy SmartAttend

on:
  push:
    branches: [ main ]

jobs:
  deploy-backend:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Deploy to Heroku
      uses: akhileshns/heroku-deploy@v3.12.12
      with:
        heroku_api_key: ${{secrets.HEROKU_API_KEY}}
        heroku_app_name: "smartattend-api"
        heroku_email: "your-email@example.com"
        appdir: "backend"

  deploy-frontend:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Deploy to Vercel
      uses: amondnet/vercel-action@v20
      with:
        vercel-token: ${{ secrets.VERCEL_TOKEN }}
        vercel-org-id: ${{ secrets.ORG_ID}}
        vercel-project-id: ${{ secrets.PROJECT_ID}}
        working-directory: ./frontend
```

## 📦 Backup Strategy

### Automated Backups

```bash
#!/bin/bash
# backup.sh

DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/backups/smartattend"

# Backup MongoDB
mongodump --uri="$MONGODB_URI" --out="$BACKUP_DIR/db_$DATE"

# Backup training images
tar -czf "$BACKUP_DIR/images_$DATE.tar.gz" TrainingImage/

# Backup student details
cp -r StudentDetails "$BACKUP_DIR/students_$DATE"

# Backup attendance records
cp -r Attendance "$BACKUP_DIR/attendance_$DATE"

# Remove old backups (keep last 30 days)
find $BACKUP_DIR -mtime +30 -delete

echo "Backup completed: $DATE"
```

### Schedule with cron

```bash
crontab -e

# Daily backup at 2 AM
0 2 * * * /path/to/backup.sh
```

## 🎯 Performance Optimization

### Backend
- Use gunicorn with multiple workers
- Enable caching
- Optimize database queries
- Use CDN for static files

### Frontend
- Enable Next.js image optimization
- Use lazy loading
- Minimize bundle size
- Enable compression

### Database
- Create indexes
- Optimize queries
- Use connection pooling
- Regular maintenance

## ✅ Post-Deployment Checklist

- [ ] Application accessible via domain
- [ ] HTTPS enabled
- [ ] Database connected
- [ ] Environment variables set
- [ ] Monitoring configured
- [ ] Backups scheduled
- [ ] Error tracking enabled
- [ ] Performance optimized
- [ ] Security hardened
- [ ] Documentation updated

## 🆘 Troubleshooting

### Application won't start
```bash
# Check logs
journalctl -u smartattend -n 50

# Check process
ps aux | grep python

# Check ports
netstat -tulpn | grep 5000
```

### Database connection issues
```bash
# Test connection
mongo --eval "db.adminCommand('ping')"

# Check MongoDB status
sudo systemctl status mongod
```

### High memory usage
```bash
# Check memory
free -h

# Restart application
sudo systemctl restart smartattend
```

## 📚 Additional Resources

- [Flask Deployment](https://flask.palletsprojects.com/en/2.3.x/deploying/)
- [Next.js Deployment](https://nextjs.org/docs/deployment)
- [MongoDB Atlas](https://docs.atlas.mongodb.com/)
- [Nginx Configuration](https://nginx.org/en/docs/)

---

**SmartAttend** - Ready for Production! 🚀
