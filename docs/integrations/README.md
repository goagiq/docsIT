# External System Integrations

## Overview

The External System Integrations module provides seamless connectivity between docsIT and various external development tools and services. This enables automated workflows, real-time notifications, and centralized management of your development ecosystem.

## Features

### 🔄 CI/CD Integration
- **GitHub Actions**: Trigger workflows, monitor runs, and manage repositories
- **GitLab CI/CD**: Pipeline management and project integration
- **Jenkins**: Build job management and automation
- **Azure DevOps**: Pipeline orchestration and project management

### 📋 Project Management Tools
- **Jira**: Issue tracking and project management
- **Trello**: Kanban board integration and task management
- **Asana**: Project planning and team collaboration
- **Slack**: Team communication and notifications

### 🌐 External APIs
- **Webhook Support**: Real-time integration with external systems
- **API Gateway**: Centralized API management and routing
- **Rate Limiting**: API usage control and monitoring
- **API Documentation**: Comprehensive OpenAPI and Markdown documentation

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Integration Manager                      │
├─────────────────────────────────────────────────────────────┤
│  CI/CD Manager  │  Project Mgmt Manager  │  External API  │
├─────────────────┼─────────────────────────┼────────────────┤
│ • GitHub        │ • Jira                 │ • Webhooks     │
│ • GitLab        │ • Trello               │ • API Gateway  │
│ • Jenkins       │ • Asana                │ • Rate Limiting│
│ • Azure DevOps  │ • Slack                │ • Documentation│
└─────────────────┴─────────────────────────┴────────────────┘
```

## Installation

The integrations module is included with docsIT. No additional installation is required.

## Configuration

### Adding an Integration

```bash
# Add GitHub Actions integration
docsit integrations add \
  --name github_actions \
  --type github_actions \
  --api-key your_github_token

# Add Jira integration
docsit integrations add \
  --name jira \
  --type jira \
  --api-key user:token \
  --base-url https://your-domain.atlassian.net

# Add Slack integration
docsit integrations add \
  --name slack \
  --type slack \
  --api-key xoxb-your-slack-token
```

### Configuration Options

| Option | Description | Required | Default |
|--------|-------------|----------|---------|
| `--name` | Integration name identifier | Yes | - |
| `--type` | Integration type | Yes | - |
| `--api-key` | API key or authentication token | Yes | - |
| `--base-url` | Service base URL | No | Service default |
| `--timeout` | Request timeout in seconds | No | 30 |
| `--webhook-url` | Webhook endpoint URL | No | - |
| `--webhook-secret` | Webhook validation secret | No | - |
| `--rate-limit` | Rate limit per minute | No | - |

## Usage

### CLI Commands

#### Basic Management
```bash
# List all integrations
docsit integrations list

# Test integration connections
docsit integrations test

# Get integration status
docsit integrations status

# Get summary
docsit integrations summary
```

#### Integration Operations
```bash
# Enable an integration
docsit integrations enable --name github_actions

# Disable an integration
docsit integrations disable --name jira

# Update configuration
docsit integrations update --name github_actions --timeout 60

# Remove an integration
docsit integrations remove --name trello
```

#### CI/CD Specific
```bash
# Get workflows/pipelines
docsit integrations cicd workflows --name github_actions --repo owner/repo
```

#### Project Management
```bash
# List projects
docsit integrations project projects --name jira
```

#### External API
```bash
# Generate API documentation
docsit integrations api docs --format openapi
docsit integrations api docs --format markdown

# List API routes
docsit integrations api routes
```

### Python API

#### Basic Usage
```python
from docsit.integrations import IntegrationManager

# Initialize manager
manager = IntegrationManager()

# Add integration
manager.add_integration(
    "github_actions",
    "github_actions",
    api_key="your_token"
)

# Test connection
if manager.test_integration("github_actions"):
    print("GitHub Actions connected successfully")

# Get status
status = manager.get_integration_status("github_actions")
print(f"Status: {status['status']}")
```

#### CI/CD Operations
```python
# Get CI/CD manager
cicd_manager = manager.get_ci_cd_manager()

# Get workflows
github_integration = cicd_manager.get_integration("github_actions")
workflows = github_integration.get_workflows("owner/repo")

# Trigger workflow
success = github_integration.trigger_workflow(
    "owner/repo",
    "workflow_id",
    ref="main"
)
```

#### Project Management Operations
```python
# Get project management manager
pm_manager = manager.get_project_mgmt_manager()

# Get projects
jira_integration = pm_manager.get_integration("jira")
projects = jira_integration.get_projects()

# Create issue
issue_key = jira_integration.create_issue(
    project_key="PROJ",
    summary="New issue",
    description="Issue description",
    issue_type="Task"
)
```

#### External API Operations
```python
# Get external API manager
api_manager = manager.get_external_api_manager()

# Register webhook
from docsit.integrations.external_apis import WebhookConfig
webhook_config = WebhookConfig(
    endpoint="/webhook/github",
    secret="webhook_secret",
    events=["push", "pull_request"]
)
api_manager.webhook_manager.register_webhook("github", webhook_config)

# Add API route
def handler(**kwargs):
    return {"message": "Hello World"}

api_manager.api_gateway.add_route("/hello", "GET", handler)

# Generate documentation
openapi_spec = api_manager.generate_api_docs("openapi")
markdown_docs = api_manager.generate_api_docs("markdown")
```

## Integration Types

### GitHub Actions
- **Authentication**: Personal Access Token
- **Features**: Workflow management, run monitoring, repository access
- **Webhooks**: Push events, pull requests, workflow runs

### GitLab CI/CD
- **Authentication**: Personal Access Token
- **Features**: Pipeline management, project integration
- **Webhooks**: Pipeline events, merge requests

### Jenkins
- **Authentication**: Username:API Token
- **Features**: Build job management, parameterized builds
- **Webhooks**: Build events, job status changes

### Azure DevOps
- **Authentication**: Personal Access Token
- **Features**: Pipeline orchestration, project management
- **Webhooks**: Build events, pull request events

### Jira
- **Authentication**: Username:API Token
- **Features**: Issue tracking, project management
- **Webhooks**: Issue events, project updates

### Trello
- **Authentication**: API Key:Token
- **Features**: Board management, card operations
- **Webhooks**: Card events, list changes

### Asana
- **Authentication**: Personal Access Token
- **Features**: Project management, task operations
- **Webhooks**: Task events, project updates

### Slack
- **Authentication**: Bot User OAuth Token
- **Features**: Message sending, channel management
- **Webhooks**: Incoming webhooks, slash commands

## Webhook Support

### Webhook Configuration
```python
webhook_config = WebhookConfig(
    endpoint="/webhook/github",
    secret="your_webhook_secret",
    events=["push", "pull_request"],
    retry_attempts=3,
    timeout=30
)
```

### Webhook Validation
All incoming webhooks are validated using HMAC-SHA256 signatures to ensure security and authenticity.

### Event Processing
```python
def handle_github_push(event):
    print(f"Push to {event.data['repository']['name']}")

# Register event handler
api_manager.webhook_manager.add_event_handler("push", handle_github_push)
```

## Rate Limiting

### Configuration
```python
from docsit.integrations.external_apis import RateLimitConfig

rate_limit_config = RateLimitConfig(
    requests_per_minute=60,
    requests_per_hour=1000,
    burst_limit=10,
    window_size=60
)
```

### Usage
```python
# Add route with rate limiting
api_manager.api_gateway.add_route(
    "/api/data",
    "GET",
    data_handler,
    rate_limit_config
)
```

## API Gateway

### Route Registration
```python
# Simple route
api_manager.api_gateway.add_route("/health", "GET", health_check)

# Route with rate limiting
api_manager.api_gateway.add_route(
    "/api/users",
    "POST",
    create_user,
    rate_limit_config
)
```

### Middleware Support
```python
def auth_middleware(request_data):
    # Add authentication logic
    request_data['user'] = get_current_user()
    return request_data

api_manager.api_gateway.add_middleware(auth_middleware)
```

### Request Handling
```python
try:
    result = api_manager.api_gateway.handle_request(
        "GET",
        "/api/data",
        user_id=123
    )
except Exception as e:
    print(f"Request failed: {e}")
```

## Data Storage

### Configuration Files
Integrations are configured and stored in `.docsit/integrations.json`:

```json
{
  "github_actions": {
    "name": "github_actions",
    "enabled": true,
    "api_key": "ghp_...",
    "timeout": 30,
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
}
```

### Logging
All integration activities are logged with appropriate log levels:
- **INFO**: Connection success, configuration changes
- **WARNING**: Connection failures, rate limit warnings
- **ERROR**: Authentication failures, API errors

## Security

### API Key Management
- API keys are stored in configuration files
- Keys are not logged or exposed in error messages
- Support for environment variable substitution

### Webhook Security
- HMAC-SHA256 signature validation
- Configurable webhook secrets
- Event type filtering

### Rate Limiting
- Per-endpoint rate limiting
- Burst protection
- Configurable limits and windows

## Error Handling

### Connection Failures
```python
try:
    if integration.test_connection():
        print("Connection successful")
    else:
        print("Connection failed")
except Exception as e:
    print(f"Connection error: {e}")
```

### API Errors
```python
try:
    workflows = integration.get_workflows("owner/repo")
except Exception as e:
    print(f"API error: {e}")
    # Handle specific error types
```

## Best Practices

### Configuration Management
- Use descriptive integration names
- Store sensitive data in environment variables
- Regularly rotate API keys and tokens

### Error Handling
- Implement proper exception handling
- Log errors with appropriate context
- Implement retry logic for transient failures

### Monitoring
- Monitor integration health regularly
- Set up alerts for connection failures
- Track API usage and rate limits

### Security
- Use least-privilege API tokens
- Validate webhook signatures
- Implement proper authentication

## Troubleshooting

### Common Issues

#### Connection Failures
- Verify API keys and tokens are valid
- Check network connectivity and firewalls
- Ensure correct base URLs for self-hosted services

#### Authentication Errors
- Verify API key format and permissions
- Check token expiration
- Ensure correct authentication method

#### Rate Limiting
- Monitor current usage against limits
- Implement exponential backoff
- Consider increasing rate limits if needed

#### Webhook Issues
- Verify webhook endpoint accessibility
- Check webhook secret configuration
- Monitor webhook delivery logs

### Debug Mode
Enable debug logging for detailed troubleshooting:

```python
import logging
logging.getLogger("docsit.integrations").setLevel(logging.DEBUG)
```

## Future Enhancements

### Planned Features
- **OAuth 2.0 Support**: Enhanced authentication flows
- **Event Streaming**: Real-time event processing
- **Advanced Analytics**: Integration performance metrics
- **Plugin System**: Custom integration development

### Integration Expansion
- **Docker**: Container management and orchestration
- **Kubernetes**: Cluster management and monitoring
- **AWS/GCP/Azure**: Cloud service integrations
- **Monitoring Tools**: Prometheus, Grafana, etc.

## Support

For issues and questions related to external system integrations:

1. Check the troubleshooting section
2. Review integration-specific documentation
3. Check API service status pages
4. Review logs for detailed error information

## Contributing

To contribute to the integrations module:

1. Follow the existing code structure
2. Implement proper error handling
3. Add comprehensive tests
4. Update documentation
5. Follow security best practices
