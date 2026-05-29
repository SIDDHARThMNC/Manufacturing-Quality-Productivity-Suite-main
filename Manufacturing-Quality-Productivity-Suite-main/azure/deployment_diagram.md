"""Deployment diagram description."""

# Manufacturing Quality & Productivity Suite - Azure Architecture

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                          Client Applications                             │
│         (Web Dashboard, Mobile App, Desktop Client)                      │
└──────────────────────────────┬──────────────────────────────────────────┘
                               │
                               ▼
┌──────────────────────────────────────────────────────────────────────────┐
│                     Azure Front Door / CDN                               │
│              (Global load balancing, DDoS protection)                    │
└──────────────────────────────┬──────────────────────────────────────────┘
                               │
        ┌──────────────────────┼──────────────────────┐
        ▼                      ▼                      ▼
┌─────────────────┐  ┌──────────────────┐  ┌─────────────────────┐
│  Azure Web App  │  │ Container Apps   │  │ Azure Functions     │
│  (FastAPI)      │  │ (Multi-tenant)   │  │ (Serverless Tasks)  │
│  Port 8000      │  │                  │  │                     │
└────────┬────────┘  └────────┬─────────┘  └────────┬────────────┘
         │                    │                     │
         └────────────────────┼─────────────────────┘
                              │
         ┌────────────────────┼────────────────────┐
         ▼                    ▼                    ▼
┌─────────────────────┐ ┌──────────────────┐ ┌──────────────┐
│  Azure OpenAI       │ │  Cognitive Search│ │ Azure ML     │
│  (GPT-4 Turbo)      │ │  (Vector Store)  │ │ (Models)     │
│  (Embeddings)       │ │                  │ │              │
└──────────┬──────────┘ └────────┬─────────┘ └──────┬───────┘
           │                     │                  │
           └─────────────────────┼──────────────────┘
                                 │
                    ┌────────────┼────────────┐
                    ▼            ▼            ▼
          ┌──────────────┐ ┌───────────┐ ┌──────────┐
          │ SQL Database │ │CosmosDB   │ │Blob      │
          │(Metadata)    │ │(Events)   │ │Storage   │
          └──────────────┘ └───────────┘ └──────────┘
                    │            │            │
                    └────────────┼────────────┘
                                 │
         ┌───────────────────────┴────────────────────────┐
         ▼                                                 ▼
┌─────────────────────────────┐    ┌─────────────────────────────┐
│   Azure Data Factory        │    │   Azure Databricks          │
│  - Data Ingestion Pipelines │    │  - PySpark ETL Jobs         │
│  - Orchestration            │    │  - ML Training              │
└─────────────────────────────┘    └─────────────────────────────┘
         │                                   │
         └───────────────┬───────────────────┘
                         ▼
         ┌───────────────────────────────┐
         │  Azure Data Lake Gen2          │
         │  - Raw Data Storage            │
         │  - Parquet/Delta Tables        │
         └───────────────────────────────┘
                         │
         ┌───────────────┴───────────────┐
         ▼                               ▼
┌──────────────────────┐      ┌────────────────────┐
│  Power BI            │      │ Azure Synapse      │
│  Dashboard &         │      │ Analytics          │
│  Reports             │      │ (Data Warehouse)   │
└──────────────────────┘      └────────────────────┘
                         │
                         ▼
         ┌───────────────────────────────┐
         │  Stakeholders & Decision      │
         │  Makers                       │
         └───────────────────────────────┘


## Security & Monitoring

┌──────────────────────────────────────────────────────────────────────────┐
│                        Azure Key Vault                                    │
│      (API Keys, Connection Strings, Certificates)                        │
└──────────────────────────────────────────────────────────────────────────┘
                               │
         ┌─────────────────────┴──────────────────────┐
         ▼                                             ▼
┌──────────────────────────────┐    ┌────────────────────────────┐
│  Azure Monitor & Log         │    │  Application Insights       │
│  Analytics                   │    │  (Performance Telemetry)    │
│  - Logs                      │    │  - Request tracing          │
│  - Metrics                   │    │  - Exception monitoring     │
│  - Alerts                    │    │  - Dependency tracking      │
└──────────────────────────────┘    └────────────────────────────┘


## Data Flow Pipeline

Raw Data → Ingestion Layer → Processing Layer → Storage Layer → Analytics Layer → Visualization

1. **Ingestion**: Azure Data Factory pulls data from manufacturing systems
2. **Processing**: Azure Databricks transforms and enriches data
3. **Storage**: Delta Lake tables in Data Lake Gen2
4. **Analytics**: Synapse for SQL queries
5. **Visualization**: Power BI dashboards


## Multi-Agent System Architecture

                    ┌─────────────────────────────┐
                    │  Agent Orchestrator         │
                    │  (FastAPI Backend)          │
                    └──────────┬──────────────────┘
                              │
        ┌─────────────────────┼──────────────────────┐
        ▼                     ▼                      ▼
┌───────────────────┐ ┌──────────────────┐ ┌──────────────────┐
│ Data Analyst      │ │ Maintenance      │ │ Quality Control  │
│ Agent             │ │ Expert Agent     │ │ Agent            │
│                   │ │                  │ │                  │
│ • Analyzes        │ │ • Predicts       │ │ • Monitors       │
│   production data │ │   maintenance    │ │   quality metrics│
│ • Identifies      │ │ • Recommends     │ │ • Generates     │
│   trends          │ │   actions        │ │   alerts         │
└──────┬────────────┘ └────────┬─────────┘ └────────┬─────────┘
       │                       │                    │
       └───────────────────────┼────────────────────┘
                               ▼
                    ┌──────────────────────────┐
                    │  MCP Message Broker      │
                    │  (Agent Communication)   │
                    └──────────────────────────┘


## Deployment Strategy

- **Development**: Local Docker containers
- **Staging**: Azure Container Instances
- **Production**: Azure Container Apps or Web App with auto-scaling

CI/CD Pipeline:
  GitHub → Azure Pipelines → ACR → Container Apps → Production
