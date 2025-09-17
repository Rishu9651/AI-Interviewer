# Deployment Guide - AI-Powered Excel Mock Interviewer

## 🚀 Quick Start (Recommended)

### Prerequisites
- Docker and Docker Compose installed
- OpenAI API key

### 1. Setup Environment
```bash
# Clone the repository
git clone <repository-url>
cd AI-Interviewer

# Copy environment template
cp env.example .env

# Edit .env file and add your OpenAI API key
# Get your API key from: https://platform.openai.com/api-keys
```

### 2. Start the Application
```bash
# Make scripts executable
chmod +x scripts/*.sh

# Start the application
./scripts/start.sh
```

### 3. Access the Application
- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **API Documentation:** http://localhost:8000/docs

## 🐳 Docker Deployment

### Development Environment
```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Production Deployment
```bash
# Deploy to production
./scripts/deploy.sh
```

## 🔧 Manual Setup (Alternative)

### Backend Setup
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
cp ../env.example .env
# Edit .env with your configuration

# Start backend
uvicorn app.main:app --reload
```

### Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

## 🌐 Production Deployment Options

### Option 1: Cloud Platform (Recommended)
- **AWS ECS** with Application Load Balancer
- **Google Cloud Run** for serverless deployment
- **Azure Container Instances** for managed containers

### Option 2: VPS/Server
- **DigitalOcean Droplet** with Docker
- **Linode** with Docker Compose
- **AWS EC2** with Docker

### Option 3: Kubernetes
- **AWS EKS** for managed Kubernetes
- **Google GKE** for Google Cloud
- **Azure AKS** for Azure

## 📊 Environment Configuration

### Required Environment Variables
```env
# Database
DATABASE_URL=postgresql://username:password@host:port/database
REDIS_URL=redis://host:port

# OpenAI
OPENAI_API_KEY=sk-your-api-key-here

# Security
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256

# Application
ENVIRONMENT=production
DEBUG=False
```

### Optional Configuration
```env
# Frontend
VITE_API_BASE_URL=https://your-api-domain.com

# Database Pool
DB_POOL_SIZE=20
DB_MAX_OVERFLOW=30

# Redis
REDIS_PASSWORD=your-redis-password
REDIS_DB=0
```

## 🔒 Security Considerations

### Production Security Checklist
- [ ] Change default SECRET_KEY
- [ ] Use strong database passwords
- [ ] Enable SSL/TLS certificates
- [ ] Configure firewall rules
- [ ] Set up monitoring and logging
- [ ] Regular security updates
- [ ] Backup strategy implementation

### SSL/TLS Setup
```bash
# Using Let's Encrypt with Certbot
certbot --nginx -d your-domain.com

# Or use cloud provider SSL certificates
# AWS: Application Load Balancer with ACM
# Google: Cloud Load Balancer with managed certificates
```

## 📈 Monitoring & Maintenance

### Health Checks
- **Backend:** `GET /health`
- **Database:** Connection monitoring
- **Redis:** Ping monitoring
- **Frontend:** Static file serving

### Logging
```bash
# View application logs
docker-compose logs -f backend
docker-compose logs -f frontend

# View database logs
docker-compose logs -f postgres
```

### Backup Strategy
```bash
# Database backup
docker-compose exec postgres pg_dump -U postgres excel_interviewer > backup.sql

# Restore database
docker-compose exec -T postgres psql -U postgres excel_interviewer < backup.sql
```

## 🚨 Troubleshooting

### Common Issues

#### 1. OpenAI API Key Issues
```bash
# Check if API key is set
grep OPENAI_API_KEY .env

# Test API key
curl -H "Authorization: Bearer $OPENAI_API_KEY" https://api.openai.com/v1/models
```

#### 2. Database Connection Issues
```bash
# Check database status
docker-compose ps postgres

# Check database logs
docker-compose logs postgres

# Test connection
docker-compose exec backend python -c "from app.core.database import engine; print(engine.execute('SELECT 1').fetchone())"
```

#### 3. Frontend Build Issues
```bash
# Clear node modules and reinstall
cd frontend
rm -rf node_modules package-lock.json
npm install

# Check for TypeScript errors
npm run build
```

#### 4. Port Conflicts
```bash
# Check what's using the ports
lsof -i :3000
lsof -i :8000
lsof -i :5432
lsof -i :6379

# Change ports in docker-compose.yml if needed
```

## 📞 Support

### Getting Help
1. Check the logs: `docker-compose logs -f`
2. Review the documentation: `/docs` endpoint
3. Check GitHub issues
4. Contact the development team

### Useful Commands
```bash
# Restart all services
docker-compose restart

# Update and restart
docker-compose pull && docker-compose up -d

# View resource usage
docker stats

# Clean up unused resources
docker system prune -a
```

## 🎯 Performance Optimization

### Production Optimizations
- Enable database connection pooling
- Configure Redis for optimal performance
- Use CDN for static assets
- Implement caching strategies
- Monitor resource usage

### Scaling Considerations
- Horizontal scaling with load balancers
- Database read replicas
- Redis clustering
- Container orchestration with Kubernetes

---

**The application is now ready for production deployment!** 🚀
