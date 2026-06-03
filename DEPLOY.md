# Deployment Guide for Google Cloud Run

This guide explains how to deploy the Multi-Agent Orchestrator to Google Cloud Run.

## Prerequisites

1.  **Google Cloud Project**: A project with billing enabled.
2.  **Google Cloud SDK**: `gcloud` CLI installed and authenticated.
3.  **Artifact Registry**: A repository created in your project (e.g., `multi-agent-repo`).

## Steps

### 1. Build and Push the Container Image

Replace `[PROJECT_ID]` and `[REGION]` (e.g., `us-central1`) with your actual values.

```bash
# Set your project ID
gcloud config set project [PROJECT_ID]

# Build the image using Cloud Build
gcloud builds submit --tag gcr.io/[PROJECT_ID]/multi-agent-orchestrator
```

### 2. Deploy to Cloud Run

```bash
gcloud run deploy multi-agent-orchestrator \
  --image gcr.io/[PROJECT_ID]/multi-agent-orchestrator \
  --platform managed \
  --region [REGION] \
  --allow-unauthenticated \
  --set-env-vars GITHUB_MCP_URL=your_github_mcp_url,JENKINS_MCP_URL=your_jenkins_mcp_url
```

## Environment Variables

- `GITHUB_MCP_URL`: The SSE endpoint URL for your GitHub MCP server.
- `JENKINS_MCP_URL`: The SSE endpoint URL for your Jenkins MCP server.
- `PORT`: (Managed by Cloud Run) Default is 8080.
