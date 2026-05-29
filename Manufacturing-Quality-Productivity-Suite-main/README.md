# Manufacturing Quality & Productivity Suite

An end-to-end Multi-Agent AI platform integrating Python full-stack development, Machine Learning, GenAI, Azure services, and data engineering for manufacturing quality control and production optimization.

## 🎯 Project Overview

This project demonstrates a real-world Data + AI engineering scenario combining:

- **Python Full-stack Backend**: FastAPI with 4+ REST APIs
- **Machine Learning**: Defect classification, anomaly detection, predictive maintenance
- **GenAI & Agents**: Multi-agent system with RAG and Model Context Protocol (MCP)
- **Azure AI Services**: Azure OpenAI, Cognitive Search, ML services
- **Data Engineering**: Data Factory, Databricks, Delta Lake, Synapse Analytics
- **Analytics**: Power BI dashboards with real-time insights
- **Cloud Deployment**: Azure Web App, Container Apps, CI/CD pipelines

## 📊 Dataset

- **5,000 rows** of synthetic manufacturing data
- **20+ features** including:
  - Production metrics (units, speed, line info)
  - Quality indicators (defect rate, defect type, quality score)
  - Equipment sensors (temperature, pressure, vibration)
  - Maintenance data (age, last maintenance, hours elapsed)
  - Environmental factors (humidity, ambient temperature)

## 🏗️ Architecture

```
Client Applications
        ↓
Azure Front Door / CDN
        ↓
    ┌───┴───┬──────────┬──────────┐
    ↓       ↓          ↓          ↓
Web App  Container  Azure        Services
        Apps       Functions
    ↓       ↓          ↓          ↓
    └───┬───┴──────────┴──────────┘
        ↓
┌───────────────────────────────────────┐
│  Multi-Agent System                   │
│  - Data Analyst Agent                 │
│  - Maintenance Expert Agent           │
│  - Quality Control Agent              │
│  - MCP Message Broker                 │
└───────────────────────────────────────┘
        ↓
┌───────────────────────────────────────┐
│  Azure AI Services                    │
│  - Azure OpenAI (GPT-4)              │
│  - Cognitive Search (RAG)            │
│  - Azure ML                          │
└───────────────────────────────────────┘
        ↓
┌───────────────────────────────────────┐
│  Data Layer                           │
│  - SQL Database                       │
│  - CosmosDB                          │
│  - Blob Storage                      │
│  - Data Lake Gen2                    │
└───────────────────────────────────────┘
```

## ✨ Key Features

### 1. **REST APIs** (4+)
- **Ingestion API**: Upload and ingest CSV data
- **ML Prediction API**: Defect classification, anomaly detection, maintenance prediction
- **Document Search API**: RAG-based knowledge retrieval
- **Agent Interaction API**: Multi-agent orchestration

### 2. **Machine Learning Models**
- **Defect Classifier**: Random Forest (200 estimators)
- **Anomaly Detector**: Isolation Forest for sensor data
- **Maintenance Predictor**: Neural Network (MLPRegressor)

### 3. **Multi-Agent System**
- **Data Analyst Agent**: Analyzes production metrics and trends
- **Maintenance Expert Agent**: Predicts failures and recommends maintenance
- **Quality Control Agent**: Monitors quality metrics and generates alerts
- **MCP Message Broker**: Enables agent-to-agent communication

### 4. **RAG (Retrieval-Augmented Generation)**
- Document search from manufacturing policies
- Contextual information for agent reasoning
- Knowledge base with:
  - Product policies
  - Inventory policies
  - Quality standards
  - Return procedures

### 5. **Azure Integration**
- **Azure OpenAI**: GPT-4 for agent intelligence
- **Key Vault**: Secure secrets management
- **AI Foundry**: Deployment patterns and configurations
- **SQL/CosmosDB**: Data persistence
- **Blob Storage**: File storage and data lakes

### 6. **Testing & Quality**
- Unit tests with pytest
- Integration tests for APIs
- Test fixtures and sample data
- Coverage reporting

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Azure account (optional, for full cloud deployment)
- Docker (optional, for containerization)

### Local Setup

1. **Clone repository**
```bash
cd Manufacturing-Quality-Productivity-Suite-main
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Generate dataset**
```bash
python -c "from data.generate_data import generate_manufacturing_dataset, save_dataset, create_cleaned_version; \
df = generate_manufacturing_dataset(5000); \
save_dataset(df); \
create_cleaned_version(df)"
```

5. **Run tests**
```bash
pytest backend/tests/ -v
```

6. **Start application**
```bash
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

7. **Access API documentation**
```
http://localhost:8000/docs  # Swagger UI
http://localhost:8000/redoc # ReDoc
```

### Using Docker

```bash
# Build image
docker build -t manufacturing-quality-ai:latest .

# Run container
docker run -p 8000:8000 \
  -e AZURE_OPENAI_ENDPOINT=your_endpoint \
  -e AZURE_OPENAI_KEY=your_key \
  manufacturing-quality-ai:latest
```

## 📁 Project Structure

```
├── azure/                    # Azure configurations
│   ├── ai_foundry_config.py
│   ├── keyvault_config.py
│   ├── deployment_diagram.md
│   └── foundry_deployment.yaml
├── backend/                  # Main application
│   ├── agents/              # Multi-agent system
│   │   ├── agent_service.py
│   │   └── mcp.py
│   ├── database/            # Database models
│   │   └── db.py
│   ├── ml/                  # Machine learning
│   │   ├── training.py
│   │   ├── prediction.py
│   │   ├── preprocessing.py
│   │   └── anomaly.py
│   ├── rag/                 # RAG service
│   │   └── rag_service.py
│   ├── routes/              # API endpoints
│   │   ├── ingestion.py
│   │   ├── ml.py
│   │   ├── documents.py
│   │   └── agents.py
│   ├── services/            # External services
│   │   └── azure_openai.py
│   ├── tests/               # Unit & integration tests
│   │   ├── test_health.py
│   │   ├── test_agents.py
│   │   └── conftest.py
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration
│   └── requirements.txt
├── data/                    # Data files
│   ├── documents/           # RAG documents
│   ├── generate_data.py     # Dataset generator
│   ├── sample_retail_sales.csv      # 5K rows
│   └── cleaned_retail_sales.csv
├── Dockerfile              # Container configuration
├── .env.example             # Environment template
├── startup.sh               # Startup script
├── pytest.ini               # Test configuration
└── README.md                # This file
```

## 🔧 API Endpoints

### Ingestion API
- `POST /api/ingestion/upload-csv` - Upload CSV data
- `POST /api/ingestion/batch-ingest` - Batch ingest records
- `GET /api/ingestion/status` - Check service status

### ML Prediction API
- `POST /api/ml/predict-defect` - Classify defect type
- `POST /api/ml/detect-anomalies` - Detect sensor anomalies
- `POST /api/ml/predict-maintenance` - Predict maintenance needs
- `POST /api/ml/batch-predict` - Batch predictions

### Document Search API
- `POST /api/documents/search` - Search documents
- `GET /api/documents/list` - List available documents
- `GET /api/documents/context` - Get contextual information

### Agent Interaction API
- `POST /api/agents/process-event` - Process production event
- `POST /api/agents/query` - Query agent system
- `GET /api/agents/status` - Get agent status
- `POST /api/agents/mcp-message` - Send MCP message

### Health & Monitoring
- `GET /health` - Health check
- `GET /` - Root endpoint
- `GET /api/v1/status` - API status
- `GET /api/v1/metrics` - System metrics

## 📊 Data Pipeline

```
Raw Data
    ↓
Ingestion (Data Factory)
    ↓
Processing (Databricks/PySpark)
    ↓
Storage (Data Lake Gen2)
    ↓
    ├── Raw Layer (Parquet)
    ├── Staged Layer (Delta)
    └── Curated Layer (Delta)
    ↓
Analytics (Synapse)
    ↓
Visualization (Power BI)
```

## 🤖 Multi-Agent System

### Agent Communication Flow

```
Production Event
    ↓
Orchestrator receives event
    ↓
    ├─→ Data Analyst Agent
    │   └─→ Analyzes metrics
    │       └─→ Publishes insights via MCP
    │
    ├─→ Maintenance Expert Agent
    │   └─→ Predicts maintenance
    │       └─→ Publishes recommendations via MCP
    │
    └─→ Quality Control Agent
        └─→ Assesses quality
            └─→ Publishes alerts via MCP
    ↓
MCP Broker aggregates responses
    ↓
Return consolidated results
```

### Agent Responsibilities

| Agent | Role | Inputs | Outputs |
|-------|------|--------|---------|
| Data Analyst | Production insights | Metrics, trends | Anomalies, patterns |
| Maintenance Expert | Equipment health | Vibration, age, usage | Urgency, actions |
| Quality Control | Quality assurance | Defect data, scores | Alerts, recommendations |

## 🧪 Testing

### Run all tests
```bash
pytest backend/tests/ -v --cov=backend --cov-report=html
```

### Run specific test file
```bash
pytest backend/tests/test_health.py -v
```

### Run with markers
```bash
pytest -m unit  # Only unit tests
pytest -m integration  # Only integration tests
```

## 📦 Deployment

### Azure Web App
```bash
# Create resource group
az group create --name manufacturing-rg --location eastus

# Create App Service plan
az appservice plan create --name manufacturing-plan --resource-group manufacturing-rg --sku S1

# Create Web App
az webapp create --resource-group manufacturing-rg --plan manufacturing-plan --name manufacturing-quality-ai

# Deploy code
az webapp deployment source config-zip --resource-group manufacturing-rg --name manufacturing-quality-ai --src deployment.zip
```

### Azure Container App
```bash
# Create container registry
az acr create --resource-group manufacturing-rg --name manufacturingregistry --sku Basic

# Build and push image
az acr build --registry manufacturingregistry --image manufacturing-quality-ai:latest .

# Create container app
az containerapp create --resource-group manufacturing-rg --name manufacturing-quality-ai \
  --image manufacturingregistry.azurecr.io/manufacturing-quality-ai:latest
```

### Docker Compose (Local)
```bash
docker-compose up -d
```

## 🔐 Security

### Key Vault Integration
- Store API keys and connection strings
- Use managed identities
- Rotate credentials regularly
- Audit access logs

### Configuration Management
- Use `.env` file for local development
- Environment variables for production
- No hardcoded secrets
- Azure Key Vault for sensitive data

## 📈 Monitoring & Logging

- **Application Insights**: Performance telemetry
- **Log Analytics**: Centralized logging
- **Azure Monitor**: Alerts and metrics
- **Custom logging**: Application-level logs

## 📚 Documentation

### API Documentation
- **Swagger UI**: `/docs`
- **ReDoc**: `/redoc`
- **OpenAPI Schema**: `/openapi.json`

### Architecture
- See `azure/deployment_diagram.md` for detailed architecture

### Data Flow
- See project structure for component relationships

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Full-stack Python development with FastAPI
- ✅ ML model training and inference pipelines
- ✅ GenAI integration with Azure OpenAI
- ✅ Multi-agent systems and orchestration
- ✅ RAG (Retrieval-Augmented Generation)
- ✅ Azure cloud architecture and services
- ✅ Data engineering with Delta Lake/Parquet
- ✅ REST API design and documentation
- ✅ Testing strategies (unit, integration)
- ✅ Docker containerization
- ✅ CI/CD pipelines
- ✅ Security best practices
- ✅ Monitoring and observability

## 🔄 CI/CD Pipeline

GitHub Actions workflow:
```
Push to main
    ↓
Run tests
    ↓
Build Docker image
    ↓
Push to ACR
    ↓
Deploy to staging
    ↓
Run integration tests
    ↓
Deploy to production
```

## 📝 Configuration

### Environment Variables
Copy `.env.example` to `.env` and configure:
```bash
cp .env.example .env
```

Key variables:
- `DATABASE_URL`: Database connection string
- `AZURE_OPENAI_ENDPOINT`: Azure OpenAI endpoint
- `AZURE_OPENAI_KEY`: Azure OpenAI API key
- `AZURE_KEYVAULT_URL`: Key Vault URL

## 🐛 Troubleshooting

### Port already in use
```bash
# On Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# On Unix
lsof -i :8000
kill -9 <PID>
```

### Module not found
```bash
# Ensure virtual environment is activated
# Reinstall dependencies
pip install --force-reinstall -r requirements.txt
```

### Azure connection issues
```bash
# Verify credentials
az account show

# Set correct subscription
az account set --subscription <subscription-id>
```

## 📞 Support & Contact

For issues and questions:
1. Check documentation
2. Review GitHub issues
3. Check logs: `logs/app.log`
4. Enable debug mode: `DEBUG=True`

## 📄 License

MIT License - See LICENSE file

## 🙏 Acknowledgments

- Azure AI services documentation
- FastAPI community
- scikit-learn and TensorFlow teams
- LangChain and CrewAI projects

---

**Last Updated**: January 2024
**Version**: 1.0.0
**Status**: Production Ready
