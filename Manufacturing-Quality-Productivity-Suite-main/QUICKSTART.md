# Manufacturing Quality & Productivity Suite - Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies (2 min)
```powershell
# Navigate to project
cd e:\Manufacturing-Quality-Productivity-Suite-main

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install all dependencies
pip install -r requirements.txt
```

### Step 2: Verify Dataset (1 min)
```powershell
# Dataset already generated! Check the files:
dir data\*.csv

# Expected files:
# - data\sample_retail_sales.csv (5000 rows)
# - data\cleaned_retail_sales.csv (4767 rows cleaned)
```

### Step 3: Run Tests (1 min)
```powershell
# Run all tests
pytest backend\tests\ -v

# Expected: 5+ tests passing
```

### Step 4: Start Application (1 min)
```powershell
# Start FastAPI server
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000

# Expected output:
# INFO:     Uvicorn running on http://0.0.0.0:8000
# INFO:     Application startup complete
```

### Step 5: Access APIs
Open in your browser:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

---

## 📊 API Examples

### Test Defect Prediction
```bash
curl -X POST http://localhost:8000/api/ml/predict-defect \
  -H "Content-Type: application/json" \
  -d '{
    "temperature_celsius": 85.5,
    "pressure_bar": 100.2,
    "vibration_level": 2.5,
    "production_speed_percent": 95.0,
    "power_consumption_kwh": 45.0
  }'
```

### Test Agent Processing
```bash
curl -X POST http://localhost:8000/api/agents/process-event \
  -H "Content-Type: application/json" \
  -d '{
    "machine_id": "M001",
    "timestamp": "2024-01-01T12:00:00",
    "temperature_celsius": 85.5,
    "pressure_bar": 100.2,
    "vibration_level": 2.5,
    "production_speed_percent": 95.0,
    "defect_rate_percent": 2.5,
    "defect_type": "Surface_Scratch",
    "power_consumption_kwh": 45.0,
    "equipment_age_days": 365,
    "last_maintenance_days_ago": 30,
    "quality_score": 97.5
  }'
```

### Search Documents
```bash
curl -X POST http://localhost:8000/api/documents/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "inventory management",
    "top_k": 3
  }'
```

---

## 🐳 Using Docker

### Option 1: Docker Compose (Easiest)
```powershell
# Start all services
docker-compose up -d

# Access API: http://localhost:8000/docs

# View logs
docker-compose logs -f fastapi

# Stop services
docker-compose down
```

### Option 2: Docker Build
```powershell
# Build image
docker build -t manufacturing-quality-ai:latest .

# Run container
docker run -p 8000:8000 manufacturing-quality-ai:latest

# Access: http://localhost:8000/docs
```

---

## 📈 Project Structure at a Glance

```
backend/                 # Main application
├── main.py            # FastAPI entry point
├── config.py          # Configuration
├── agents/            # Multi-agent system
├── ml/                # Machine learning models
├── rag/               # Document retrieval
├── routes/            # API endpoints
├── database/          # Data models
├── services/          # External services
└── tests/             # Unit & integration tests

data/
├── generate_data.py   # Dataset generator
├── sample_retail_sales.csv      # Raw data (5K rows)
├── cleaned_retail_sales.csv     # Cleaned data (4.7K rows)
└── documents/         # RAG knowledge base

azure/                 # Azure configurations
├── ai_foundry_config.py
├── keyvault_config.py
└── deployment_diagram.md
```

---

## ✅ Checklist: What's Included

- ✅ **5000-row synthetic manufacturing dataset** (with 24 features)
- ✅ **FastAPI backend** with 4+ REST APIs
- ✅ **3 ML models** (Defect Classifier, Anomaly Detector, Maintenance Predictor)
- ✅ **Multi-agent system** (Data Analyst, Maintenance Expert, Quality Control)
- ✅ **RAG service** with document search
- ✅ **MCP message broker** for agent communication
- ✅ **Azure integration** (Key Vault, OpenAI, AI Foundry)
- ✅ **Unit & integration tests** (pytest)
- ✅ **Docker configuration** (Dockerfile, docker-compose)
- ✅ **CI/CD pipeline** (GitHub Actions)
- ✅ **Complete documentation** (README, Architecture, Reflection)
- ✅ **Deployment manifests** (Kubernetes YAML)

---

## 🔧 Common Commands

```powershell
# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest backend\tests\ -v

# Run with coverage
pytest backend\tests\ --cov=backend --cov-report=html

# Start server
python -m uvicorn backend.main:app --reload

# Start with gunicorn (production)
gunicorn -w 4 -k uvicorn.workers.UvicornWorker backend.main:app

# Format code
black backend/

# Check linting
pylint backend/

# Generate dataset
python -c "from data.generate_data import *; df = generate_manufacturing_dataset(5000); save_dataset(df)"

# Train models
python train_models.py

# Docker build
docker build -t manufacturing-quality-ai:latest .

# Docker run
docker run -p 8000:8000 manufacturing-quality-ai:latest
```

---

## 🐛 Troubleshooting

### Port 8000 Already in Use
```powershell
# Windows: Find and kill process
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -i :8000
kill -9 <PID>
```

### Module Not Found Error
```powershell
# Ensure virtual environment is activated
# Reinstall dependencies
pip install --force-reinstall -r requirements.txt
```

### Tests Failing
```powershell
# Check test output
pytest backend\tests\test_health.py -v -s

# Run specific test
pytest backend\tests\test_health.py::test_health_check -v
```

---

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| **README.md** | Comprehensive project overview (1000+ lines) |
| **ARCHITECTURE.md** | Detailed technical architecture |
| **REFLECTION.md** | Lessons learned & best practices |
| **azure/deployment_diagram.md** | Azure architecture & components |

---

## 🎯 Next Steps

### For Development
1. ✅ Explore the API at http://localhost:8000/docs
2. ✅ Try the test endpoints
3. ✅ Review code in `backend/routes/`
4. ✅ Check ML models in `backend/ml/`
5. ✅ Study agent implementation in `backend/agents/`

### For Production
1. Configure Azure resources (see `.env.example`)
2. Set up CI/CD with GitHub Actions
3. Deploy with Docker to Azure Container Apps
4. Monitor with Application Insights
5. Set up alerts in Azure Monitor

### For Enhancement
1. Train ML models on your own data (`python train_models.py`)
2. Add new agents in `backend/agents/`
3. Extend RAG with more documents
4. Integrate with your data sources
5. Add Power BI dashboard

---

## 💡 Tips & Tricks

### Hot Reload Development
```powershell
# Use --reload flag to auto-restart on code changes
python -m uvicorn backend.main:app --reload
```

### Debug Mode
```powershell
# Set debug mode
$env:DEBUG = "True"
```

### Test Specific Component
```powershell
# Run agent tests only
pytest backend\tests\test_agents.py -v

# Run with markers
pytest -m unit
```

### View API Schema
```powershell
# OpenAPI schema (JSON)
curl http://localhost:8000/openapi.json | python -m json.tool
```

---

## 📞 Support

- **API Docs**: http://localhost:8000/docs (interactive)
- **Health Status**: http://localhost:8000/health
- **Architecture**: Read `ARCHITECTURE.md`
- **Lessons Learned**: Read `REFLECTION.md`
- **README**: Read `README.md` for comprehensive guide

---

## ⏱️ Estimated Time to Proficiency

- **Get started**: 5 minutes (this guide)
- **Understand architecture**: 15 minutes (read ARCHITECTURE.md)
- **Modify first endpoint**: 30 minutes (edit a route)
- **Add new agent**: 1-2 hours (study existing agents)
- **Deploy to Azure**: 30 minutes (follow deployment guide)

---

**Happy building! 🚀**

For detailed information, see README.md, ARCHITECTURE.md, and REFLECTION.md
