# EnerMind AI - ADK Multi-Agent Architecture

EnerMind AI uses Google ADK to define a multi-agent architecture for industrial energy management.

## Agents

- `root_agent`: Main coordinator for the EnerMind AI system
- `energy_agent`: Analyzes industrial energy KPI data
- `recommendation_agent`: Generates ISO 50001-style energy efficiency recommendations
- `document_agent`: Summarizes energy documents, audit reports, and management reviews
- `manager_agent`: Coordinates specialist agent outputs for management decisions

## Current Integration

The MVP dashboard uses the existing Python workflow and Gemini integration.

The ADK layer defines the production-ready multi-agent structure and prepares the project for future deployment with Agent Runtime and MCP tools.