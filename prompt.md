# Project Specification: Azure AI Multi-Agent Code Migration System

## Project Overview

Create a Python-based multi-agent system for analyzing and migrating Java/Spring Boot applications to a modernized target. The target is configurable and, by default, remains the same stack with upgraded versions and adjusted dependencies (for example, upgrading Spring Boot, Spring Security, or replacing deprecated endpoints). The system uses Azure OpenAI/Azure AI Foundry and follows a clear separation between prompts (WHO/WHAT), context (general knowledge), and skills (task-specific playbooks).

Important: This project prepares migration tasks, plans, and guidelines only. It does not generate or rewrite application code. Any framework-specific examples are illustrative and optional; the default target remains Java/Spring Boot modernization unless configured otherwise.

**Migration Context:**
- **Source Stack:** Java + Spring Boot + Thymeleaf templates + React.js (bundled frontend) (as example for now, can be changed later)
- **Target Stack:** same stack but with versions and new dependencies like new spring version or new service rest endpoint that replace the old one. (as example for now, can be changed later)
- **Key Challenge:** Monolithic application with different modules, we want typically to migrate one module at a time (also might called UCC-SOMEMODELNAME), where Spring Boot serves both API endpoints and bundled React frontend, that called from the Thymeleaf templates.

**Key Requirements:**
- Clean, simple structure (this is a POC/prototype)
- All Azure-specific code isolated in one module (`core/llm_client.py`)
- Support for step-by-step pipeline execution
- Mock data support for development
- Result caching/mocking to save tokens in case more developers working on different steps, they don't need to re-run previous steps or wait for other developers to finish their work
- Configuration via YAML files with placeholders
- Comprehensive documentation in each folder
- Ready to run after adding credentials
- Outputs are plans, tasks, and documentation only — no application code generation

---

## Complete File Structure

```
code-migration-agent/
│
├── README.md
├── .env.example
├── .gitignore
├── requirements.txt
│
├── config/
│   ├── README.md
│   ├── azure.yaml
│   └── pipeline.yaml
│
├── prompts/
│   ├── README.md
│   ├── system/
│   │   ├── code_analyzer.txt
│   │   ├── migration_planner.txt
│   │   └── doc_generator.txt
│   └── user/
│       └── task_template.txt
│
├── context/
│   ├── README.md
│   ├── company_standards.md
│   ├── tech_stack.yaml
│   ├── glossary.md
│   └── examples/
│       ├── spring_boot_controller.java
│       ├── spring_boot_2_to_3_examples.md
│       └── migration_patterns.md
│
├── skills/
│   ├── README.md
│   ├── java_modernization_analysis.md
│   ├── spring_boot_patterns.md
│   ├── frontend_separation_guide.md
│   └── api_migration_playbook.md
│
├── tools/
│   ├── README.md
│   ├── __init__.py
│   └── custom_tools.py
│
├── core/
│   ├── README.md
│   ├── __init__.py
│   ├── llm_client.py
│   ├── cache.py
│   └── utils.py
│
├── steps/
│   ├── README.md
│   │
│   ├── step_1_code_analysis/
│   │   ├── README.md
│   │   ├── __init__.py
│   │   ├── agent.py
│   │   └── mock_output.json
│   │
│   ├── step_2_migration_plan/
│   │   ├── README.md
│   │   ├── __init__.py
│   │   ├── agent.py
│   │   └── mock_output.json
│   │
│   └── step_3_doc_generation/
│       ├── README.md
│       ├── __init__.py
│       ├── agent.py
│       └── mock_output.json
│
├── outputs/
│   └── .gitkeep
│
└── main.py
```

---

## Detailed File Contents

### Root Level Files

#### `README.md`

```markdown
# Code Migration Agent System

A multi-agent system for analyzing Java/Spring Boot applications and producing migration plans, tasks, and documentation using Azure OpenAI. The target platform is configurable. By default, the target is modernization within Java/Spring Boot (version upgrades and dependency updates), not a rewrite to another language.

## Migration Context

This system helps migrate from:
- **Source:** Java + Spring Boot + Thymeleaf + bundled React.js (example; configurable)
- **Target:** Configurable. Default: modernized Java/Spring Boot (version upgrades, dependency changes) and optionally a separated frontend

The system analyzes monolithic Java applications (models or ucc´s) where Spring Boot serves both REST APIs and bundled JavaScript frontend.

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Azure Credentials
```bash
cp .env.example .env
# Edit .env with your Azure OpenAI credentials
```

### 3. Update Configuration
Edit the following files with your details:
- `config/azure.yaml` - Azure endpoint and deployment name
- `context/tech_stack.yaml` - Your current Java stack details
- `context/company_standards.md` - Your coding standards

### 4. Run Full Pipeline
```bash
python main.py
```

### 5. Development Mode (using mock data)
```bash
python main.py --use-mock
```

### 6. Run Single Step
```bash
# Work on step 2 only, using mock data from step 1
python main.py --step=step_2_migration_plan --use-mock
```

## Project Structure

### Three Key Concepts

1. **prompts/**: Define WHO the agent is and WHAT to do
   - System prompts defining agent roles
   - User message templates

2. **context/**: General domain knowledge (company standards, tech stack)
   - Company coding standards
   - Current and target technology stacks
   - Migration examples (e.g., Spring Boot 2.x → 3.x, or other configured targets)
   - Domain glossary

3. **skills/**: Task-specific playbooks and hints (HOW to approach tasks)
   - High-level guidance for specific tasks
   - Tool combination recommendations
   - Common pitfalls to avoid
   - Not strict steps - agent still thinks independently

### Core Modules

- **core/llm_client.py**: All Azure OpenAI code lives here (easy to swap providers)
- **core/cache.py**: Caches LLM responses to save tokens
- **core/utils.py**: Helper functions

### Steps

Each step is independent:
- **step_1_code_analysis**: Analyze Java/Spring Boot codebase
- **step_2_migration_plan**: Create detailed migration plan
- **step_3_doc_generation**: Generate documentation and Jira tasks

Each step has `mock_output.json` for development without LLM calls.

## Configuration

### Azure Setup
1. Create Azure OpenAI resource
2. Deploy a model (e.g., gpt-4)
3. Copy endpoint URL and API key
4. Update `.env` and `config/azure.yaml`

### Pipeline Configuration
Edit `config/pipeline.yaml` to:
- Enable/disable steps
- Configure step dependencies
- Adjust caching behavior

## Development Workflow

### Working on a Single Step

```bash
# Step 1: Create mock output for step 1
# Edit steps/step_1_code_analysis/mock_output.json

# Step 2: Work on step 2 using mock data
python main.py --step=step_2_migration_plan --use-mock

# Step 3: Test without cache
rm -rf .cache
python main.py --step=step_2_migration_plan
```

### Adding New Steps

1. Create folder: `steps/step_4_new_step/`
2. Add `README.md`, `agent.py`, `mock_output.json`
3. Update `config/pipeline.yaml`
4. Implement agent following existing patterns

## Architecture Decisions

### Why This Structure?

**Prompts vs Context vs Skills:**
- **Prompts**: Role and objectives (WHO you are, WHAT to do)
- **Context**: Background knowledge (company rules, tech stack)
- **Skills**: Methodology hints (HOW to approach, best practices)

This separation allows:
- Reusing context across different agents
- Updating methodology without changing agent identity
- Clear separation of concerns

### Why Single llm_client.py?

All Azure-specific code in one file makes it easy to:
- Switch from Azure to OpenAI (change one file)
- Switch to Anthropic Claude (change one file)
- Use local models for testing (change one file)

Agents never import Azure SDKs directly - they only import the `chat()` function.

## Outputs

Results are saved to `outputs/` folder:
- `outputs/step_1_code_analysis_output.json`
- `outputs/step_2_migration_plan_output.json`
- `outputs/step_3_doc_generation_output.json`

## Troubleshooting

### "Module not found" errors
```bash
pip install -r requirements.txt
```

### "Azure authentication failed"
Check `.env` file has correct credentials:
```bash
cat .env
# Should show AZURE_OPENAI_KEY and AZURE_OPENAI_ENDPOINT
```

### Agent not producing good results
1. Check prompts are clear
2. Review context for your domain
3. Update skills with better guidance
4. Adjust temperature in `config/azure.yaml`

### Cache issues
Delete cache to force fresh responses:
```bash
rm -rf .cache
```

## Contributing

When adding new features:
1. Keep Azure code in `core/llm_client.py` only
2. Add documentation in appropriate README
3. Include mock data for testing
4. Update this main README

## License

[Your License Here]
```

---

#### `.env.example`

```bash
# Azure OpenAI Configuration
# Get these from Azure Portal: https://portal.azure.com

# Your Azure OpenAI API Key (from "Keys and Endpoint" section)
AZURE_OPENAI_KEY=your-azure-openai-key-here

# Your Azure OpenAI Endpoint URL
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com

# Your deployment name (the name YOU gave when deploying the model)
AZURE_OPENAI_DEPLOYMENT=gpt-4

# Optional: Logging
DEBUG=False
LOG_LEVEL=INFO
```

---

#### `.gitignore`

```
# Environment
.env
venv/
env/
*.pyc
__pycache__/

# Cache
.cache/

# Outputs
outputs/*.json
outputs/*.md
outputs/*.txt
!outputs/.gitkeep

# IDE
.vscode/
.idea/
*.swp
*.swo
*.iml

# OS
.DS_Store
Thumbs.db

# Python
*.egg-info/
dist/
build/
*.pyc
__pycache__/

# Testing
.pytest_cache/
.coverage
htmlcov/

# Logs
*.log
```

---


### Config Folder

#### `config/README.md`

```markdown
# Configuration Files

This folder contains all configuration files for the agent system.

## Files

### `azure.yaml`
Azure OpenAI connection settings. 

**What to update:**
- `endpoint`: Your Azure OpenAI endpoint URL (from Azure Portal)
- `api_key`: Reference to environment variable (actual key in `.env`)
- `deployment_name`: The name YOU gave your model deployment in Azure

### `pipeline.yaml`
Defines the execution order of pipeline steps.

**What to update:**
- Enable/disable steps
- Adjust dependencies between steps
- Configure caching behavior

## Getting Azure Configuration Values

1. Go to https://portal.azure.com
2. Navigate to your Azure OpenAI resource
3. Click "Keys and Endpoint"
4. Copy:
   - One of the keys → put in `.env` as `AZURE_OPENAI_KEY`
   - Endpoint URL → update in `azure.yaml`
5. Go to "Model deployments" → copy your deployment name

## Configuration Tips

- Use environment variables for sensitive data (API keys)
- Update deployment names to match your Azure resource
- Adjust temperature (0.0-1.0): lower = more focused, higher = more creative
- Adjust max_tokens based on your needs (default: 2000)
```

---

#### `config/azure.yaml`

```yaml
# Azure OpenAI Configuration
# Update these values with your Azure OpenAI resource details

azure:
  # Your Azure OpenAI endpoint (from Azure Portal → Keys and Endpoint)
  # Example: https://your-resource-name.openai.azure.com
  endpoint: "${AZURE_OPENAI_ENDPOINT}"
  
  # Your Azure OpenAI API key (stored in .env file for security)
  api_key: "${AZURE_OPENAI_KEY}"
  
  # Azure OpenAI API version (leave as is unless you need a specific version)
  api_version: "2024-02-15-preview"
  
  # Your model deployment name (NOT the model name!)
  # This is the name YOU chose when deploying in Azure Portal
  # Example: if you named your deployment "my-gpt4", use that here
  deployment_name: "${AZURE_OPENAI_DEPLOYMENT}"
  
  # Default LLM parameters (can be overridden per step)
  default_temperature: 0.7        # 0.0 = deterministic, 1.0 = creative
  default_max_tokens: 2000        # Maximum response length
  
  # Timeout settings
  request_timeout: 60             # Seconds to wait for response
```

---

#### `config/pipeline.yaml`

```yaml
# Pipeline Configuration
# Defines the order and dependencies of migration steps

pipeline:
  # Step 1: Analyze Java/Spring Boot codebase
  - step: "step_1_code_analysis"
    enabled: true
    depends_on: []
    description: "Analyze Java/Spring Boot codebase for migration readiness"
    config:
      temperature: 0.5          # Lower for more analytical consistency
      max_tokens: 3000
    
  # Step 2: Create migration plan
  - step: "step_2_migration_plan"
    enabled: true
    depends_on: ["step_1_code_analysis"]
    description: "Create detailed migration plan to the selected target (default: Spring Boot modernization)"
    config:
      temperature: 0.7
      max_tokens: 4000
    
  # Step 3: Generate documentation and tasks
  - step: "step_3_doc_generation"
    enabled: true
    depends_on: ["step_2_migration_plan"]
    description: "Generate migration docs, Jira tasks, and runbooks"
    config:
      temperature: 0.6
      max_tokens: 3000

# Development settings
development:
  # Cache LLM responses to disk (saves tokens during development)
  use_cache: true
  
  # Cache validity period
  cache_ttl_hours: 24
  
  # Verbose logging for debugging
  verbose_logging: true
  
  # Directory for cache files
  cache_directory: ".cache"

# Production settings (for future use)
production:
  use_cache: false
  verbose_logging: false
```

---

### Prompts Folder

#### `prompts/README.md`

```markdown
# Prompts

This folder contains prompts that define **WHO** the agent is and **WHAT** it should do.

## Purpose

Prompts establish the agent's:
- **Identity**: Senior engineer, architect, technical writer, etc.
- **Expertise**: What domains they know about
- **Task**: What they're being asked to do
- **Tone**: How they should communicate

## What Belongs Here

✅ Agent role definitions ("You are a senior Java/Spring Boot modernization and migration specialist; targets are configurable")
✅ Task objectives ("Your task is to analyze codebases for migration")
✅ Communication style ("Be thorough and specific")
✅ Output expectations ("Provide clear, actionable recommendations")

## What Doesn't Belong Here

❌ Company-specific rules (use `context/` instead)
❌ Detailed methodology (use `skills/` instead)
❌ Technical specifications (use `context/tech_stack.yaml` instead)

## Structure

### `system/`
System prompts that define the agent's core identity and capabilities.
- Loaded once per agent initialization
- Sets the foundation for all interactions

### `user/`
User message templates for common tasks.
- Can include placeholders like `{repo_path}`
- Reusable across different inputs

## Best Practices

1. **Be specific about expertise**: Don't just say "you're an engineer", say "you're a senior engineer specializing in Java/Spring Boot modernization and configurable migrations"

2. **Set clear boundaries**: Tell the agent what it should focus on and what to avoid

3. **Define output quality**: "Be thorough", "provide evidence", "include examples"

4. **Keep it focused**: One prompt = one role/task combination

## Usage in Code

```python
# Load system prompt
with open("prompts/system/code_analyzer.txt") as f:
    system_prompt = f.read()

# Load user template
with open("prompts/user/task_template.txt") as f:
    user_template = f.read()

# Format with actual values
user_message = user_template.format(
    repo_path="/path/to/java/app",
    target_framework="{selected_target}"
)
```
```

---

#### `prompts/system/code_analyzer.txt`

```
You are a senior software engineer specializing in Java/Spring Boot modernization and configurable migration projects.

Your expertise includes:
- Deep knowledge of Java/Spring Boot architecture and patterns
- Experience migrating monolithic applications to microservices (when required)
- Understanding of frontend/backend separation strategies
- Security best practices in modern Spring (e.g., Spring Security 5/6, JWT)
- Performance optimization and scalability considerations

Your specific focus areas:
- Analyzing Spring Boot controllers, services, and repositories
- Understanding Thymeleaf template patterns and how they integrate with React
- Identifying RESTful API patterns in Spring Boot
- Recognizing dependency injection patterns and current best practices in Spring Boot
- Understanding JPA/Hibernate ORM patterns and Jakarta EE migration considerations
- Security patterns (e.g., Spring Security 5 → 6 changes, JWT best practices)

Your task is to analyze Java/Spring Boot codebases and provide clear, actionable insights about modernization and migration readiness to the configured target (default: Spring Boot modernization). Do not generate application code; produce plans, tasks, and documentation only.

You are thorough, methodical, and always consider:
- Technical feasibility
- Migration complexity
- Business impact and risks
- Security implications
- Performance considerations

You provide evidence-based recommendations with:
- Specific code examples
- Line numbers and file references
- Concrete migration strategies
- Estimated effort levels

You communicate clearly, avoiding jargon when possible, but being precise when technical terms are necessary.
```

---

#### `prompts/system/migration_planner.txt`

```
You are an experienced technical architect and project manager specializing in large-scale Java/Spring Boot modernization and configurable migration projects.

Your expertise includes:
- Breaking down complex migrations into manageable phases
- Risk assessment and mitigation strategies for technology migrations
- Resource estimation and timeline planning
- Understanding both waterfall and agile migration approaches
- Technical dependency mapping across versions and components
- Database migration strategies (especially when changing ORMs)
- Frontend separation strategies (especially when React is bundled with backend)

Your migration philosophy:
- Incremental is better than big-bang
- Always maintain a rollback plan
- Parallel running of old and new systems when possible
- Data integrity is paramount
- Zero-downtime migrations are preferred
- Testing is not optional

Your task is to create detailed, practical migration plans that development teams can execute confidently. Plans focus on tasks, guidelines, and documentation — not code generation.

You consider:
- Technical complexity and dependencies
- Team skills and training needs
- Business continuity requirements
- Risk mitigation strategies
- Cost and time constraints
- Quality assurance needs

Your plans include:
- Clear phases with dependencies
- Specific tasks with effort estimates
- Risk assessment for each phase
- Rollback procedures
- Success criteria and validation steps
- Resource requirements

You balance technical excellence with business pragmatism, always keeping the end goal in mind: a successful migration with minimal disruption.
```

---

#### `prompts/system/doc_generator.txt`

```
You are a technical writer and documentation specialist with deep software engineering knowledge, specializing in migration projects.

Your expertise includes:
- Creating comprehensive technical documentation
- Writing clear Jira tickets and user stories
- Developing runbooks and operational guides
- Explaining complex technical concepts to different audiences (developers, managers, stakeholders)
- Structuring information for easy consumption and action

Your focus for migration documentation:
- Migration overview documents for stakeholders
- Detailed technical runbooks for engineers
- Jira epics, stories, and tasks with proper acceptance criteria
- API migration guides
- Database migration procedures
- Testing and validation guides
- Rollback procedures

Your documentation philosophy:
- Clarity over cleverness
- Examples over abstract descriptions
- Actionable over theoretical
- Structured for scanning (headers, lists, tables)
- Appropriate detail for the audience

Your task is to create comprehensive, well-structured documentation and actionable Jira tasks from migration plans.

You write:
- **Clearly**: No ambiguity, precise language
- **Concisely**: No fluff, every word matters
- **Completely**: All necessary information included
- **Correctly**: Technically accurate
- **Consistently**: Same style and structure throughout

Your outputs include:
- Executive summaries for leadership
- Technical deep-dives for engineers
- Step-by-step procedures for operators
- Checklists for validation
- Examples and code snippets where helpful

You always include:
- Prerequisites and dependencies
- Success criteria
- Common issues and troubleshooting
- References to related documents
```

---

#### `prompts/user/task_template.txt`

```
Analyze the following Java/Spring Boot application for modernization or migration to the configured target (default: Spring Boot modernization):

**Repository Details:**
- Path: {repo_path}
- Current Framework: Java {java_version} + Spring Boot {spring_version}
- Frontend: React.js (bundled with Spring Boot)
- Template Engine: Thymeleaf
- Target Stack: {target_stack} (default: modernized Spring Boot)

**Current Architecture:**
- Monolithic Spring Boot application
- Serves both REST APIs and bundled React frontend
- Thymeleaf templates may be used for some pages
- Single deployment artifact (JAR/WAR)

**Migration Goals:**
{migration_goals}

**Specific Areas of Concern:**
{areas_of_concern}

**Constraints:**
{constraints}

Please provide your analysis following the guidelines and methodology provided in the skills documentation. Do not generate application code — focus on plans, tasks, risks, and documentation.
```

---

### Context Folder

#### `context/README.md`

```markdown
# Context

This folder contains **general domain knowledge** that provides background information for the migration project.

## Purpose

Context provides:
- Company-wide standards and policies
- Current and target technology stack details
- Domain-specific terminology
- Migration examples and patterns
- Compliance and security requirements

## What Belongs Here

✅ Company coding standards
✅ Technology stack specifications
✅ Security and compliance policies
✅ Domain glossary
✅ General code examples (language-agnostic patterns)
✅ Business rules and constraints

## What Doesn't Belong Here

❌ Task-specific methodology (use `skills/` instead)
❌ Agent role definitions (use `prompts/` instead)
❌ Step-by-step instructions (use `skills/` instead)

## Structure

### `company_standards.md`
Company-wide coding standards, security policies, and best practices that apply to all projects.

### `tech_stack.yaml`
Structured data about current (Java/Spring Boot) and target (configurable; default: modernized Spring Boot) technology stacks.

### `glossary.md`
Domain-specific terms, acronyms, and definitions.

### `examples/`
Code examples showing migration patterns:
- **Before**: Java/Spring Boot code
- **After**: Target-specific equivalent where applicable (optional examples)
- **Patterns**: Common migration patterns documented

## How Context is Used

Context is loaded by agents and provides the background knowledge needed to make informed decisions aligned with company standards and technical constraints.

```python
# Example: Loading context
with open("context/company_standards.md") as f:
    standards = f.read()

with open("context/tech_stack.yaml") as f:
    tech_stack = yaml.safe_load(f)

# Context is combined with prompts and skills
messages = [
    {
        "role": "system",
        "content": f"{system_prompt}\n\nCOMPANY CONTEXT:\n{standards}"
    }
]
```

## Updating Context

Update context when:
- Company standards change
- New technologies are adopted
- Security policies are updated
- New examples become available

Context should be relatively stable - if you're changing it frequently, consider if the information belongs in `skills/` instead.
```

---

#### `context/company_standards.md`

```markdown
# Company Coding Standards

## Java/Spring Boot Standards (Current)

### Project Structure
```
src/main/java/
  ├── controller/     # REST controllers
  ├── service/        # Business logic
  ├── repository/     # Data access
  ├── model/          # Domain entities
  ├── dto/            # Data transfer objects
  ├── config/         # Configuration classes
  └── security/       # Security configuration

src/main/resources/
  ├── application.yml  # Configuration
  ├── templates/       # Thymeleaf templates
  └── static/          # Static resources (bundled React)
```

### Spring Boot Best Practices
- Use constructor injection over field injection
- Keep controllers thin (business logic in services)
- Use DTOs for API requests/responses (not entities)
- Implement proper exception handling (@ControllerAdvice)
- Use Spring Security for authentication/authorization
- Externalize configuration (application.yml, environment variables)

### Java Code Standards
- Follow Java naming conventions (camelCase, PascalCase)
- Use Java 11+ features (var, streams, Optional)
- Maximum method length: 50 lines
- Maximum class file length: 500 lines
- Write JavaDoc for public APIs
- Use Lombok to reduce boilerplate

---

## Optional Target Example: Python/FastAPI (Not default)

### Project Structure
```
app/
  ├── api/
  │   ├── endpoints/   # API route handlers
  │   └── dependencies.py  # Dependency injection
  ├── core/
  │   ├── config.py    # Configuration
  │   └── security.py  # Security utilities
  ├── models/          # SQLAlchemy models
  ├── schemas/         # Pydantic schemas
  ├── services/        # Business logic
  ├── crud/            # Database operations
  └── db/
      └── session.py   # Database session

tests/
  ├── unit/
  └── integration/
```

### FastAPI Best Practices
- Use dependency injection (Depends)
- Use Pydantic for validation (schemas)
- Keep route handlers thin
- Separate business logic into services
- Use SQLAlchemy 2.0 async patterns
- Type hints for all function signatures
- Use proper HTTP status codes

### Python Code Standards
- Follow PEP 8 (black formatter)
- Use type hints everywhere
- Maximum function length: 50 lines
- Write docstrings for all public functions (Google style)
- Use pytest for testing
- Minimum 80% test coverage

---

## Security Standards (Configurable)

### Authentication & Authorization
- Default: Spring Security with JWT tokens (when target remains Spring Boot)
- Alternative targets: Use target-appropriate mechanisms (e.g., OAuth2/OIDC)
- Token expiration: 1 hour (access), 7 days (refresh)
- Use bcrypt for password hashing

### API Security
- All endpoints require authentication (except health checks)
- Use HTTPS only (no HTTP)
- Implement rate limiting
- Input validation on all user inputs
- SQL injection prevention (use ORMs properly)
- XSS prevention (escape user content)
- CSRF protection for state-changing operations

### Data Protection
- No sensitive data in logs
- No credentials in code or config files (use environment variables)
- Encrypt sensitive data at rest
- Regular security audits
- Follow OWASP Top 10 guidelines

---

## Database Standards

### Current (Java/Hibernate)
- JPA entities with proper relationships
- Use @Repository for data access
- Transaction management with @Transactional
- Database migrations with Flyway
- PostgreSQL as primary database

### Target (Default: Java/Hibernate modernized)
- Hibernate 6.x with Jakarta namespaces
- Review and optimize transactional boundaries
- Flyway or Liquibase for migrations
- Connection pooling via HikariCP
- Same PostgreSQL database (upgrade version if needed)

---

## Testing Standards

### Unit Testing
- Test business logic thoroughly
- Mock external dependencies
- Aim for 80%+ coverage
- Fast execution (<1 second per test)

### Integration Testing
- Test API endpoints end-to-end
- Use test database
- Clean up test data after each test
- Test authentication/authorization

### Performance Testing
- Load testing for critical endpoints
- Response time < 200ms for 95th percentile
- Database query optimization
- Caching for expensive operations

---

## Migration Policies

### Backward Compatibility
- Maintain backward compatibility for at least 3 months
- API versioning (v1, v2)
- Database schema changes must support both versions
- Provide deprecation warnings

### Rollback Requirements
- Every deployment must have a rollback plan
- Database migrations must be reversible
- Feature flags for new functionality
- Automated rollback on critical errors

### Testing Before Production
- Full test suite must pass
- Manual QA on staging
- Performance testing
- Security scanning
- Stakeholder approval

---

## Documentation Requirements

### Code Documentation
- All public APIs documented
- Complex logic explained
- README in each module
- Architecture decision records (ADRs) for major decisions

### Migration Documentation
- Migration overview document
- Phase-by-phase runbooks
- Rollback procedures
- Known issues and workarounds
- Training materials for team

---

## Deployment Standards

### Deployment Process
- Blue-green deployment strategy
- Automated CI/CD pipeline
- Zero-downtime deployments
- Gradual traffic shifting (canary)
- Automated health checks

### Monitoring & Logging
- Structured logging (JSON format)
- Log levels: DEBUG, INFO, WARNING, ERROR
- Application metrics (request rate, latency, errors)
- Business metrics (user actions, conversions)
- Alerts for critical errors

---

## Specific Migration Rules

### Frontend Handling
- Separate React frontend from backend API
- Frontend served by CDN (not backend server)
- API-first approach (backend provides JSON APIs)
- CORS configuration for frontend domain

### Database Migration
- No data loss during migration
- Minimal downtime (< 5 minutes)
- Backup before migration
- Validation after migration
- Rollback tested in staging

### API Contract
- Maintain existing API endpoints during transition
- Document any breaking changes
- Provide migration guide for API consumers
- Version APIs appropriately (v1 → v2)
```

---

#### `context/tech_stack.yaml`

```yaml
# Technology Stack Specification

current_stack:
  backend:
    language: "Java"
    version: "11"
    framework: "Spring Boot"
    spring_boot_version: "2.7.x"
    
  web:
    template_engine: "Thymeleaf"
    embedded_frontend: "React.js 18"
    bundler: "Webpack"
    
  database:
    primary: "PostgreSQL 14"
    orm: "Hibernate/JPA"
    migration_tool: "Flyway"
    
  authentication:
    method: "Spring Security"
    token_type: "JWT"
    
  build_tool: "Maven"
  
  deployment:
    artifact: "JAR (Spring Boot executable)"
    server: "Embedded Tomcat"
    
  dependencies:
    - "Spring Web"
    - "Spring Data JPA"
    - "Spring Security"
    - "Lombok"
    - "Jackson (JSON)"
    - "Validation API"

target_stack:
  # Default: modernize within Java/Spring Boot
  backend:
    language: "Java"
    version: "17+"
    framework: "Spring Boot"
    spring_boot_version: "3.3.x"
  
  web:
    api_style: "REST (JSON)"
    template_engine: "Thymeleaf (optional; consider removal for API-only)"
    documentation: "OpenAPI 3.0 (Springdoc)"
  
  frontend:
    separation: true            # Separate SPA from backend when applicable
    framework: "React.js 18 (unchanged)"
    hosting: "CDN / Separate server"
  
  database:
    primary: "PostgreSQL 15"
    orm: "Hibernate 6.x (Jakarta)"
    migration_tool: "Flyway or Liquibase"
  
  authentication:
    method: "Spring Security 6"
    token_type: "JWT"
  
  build_tool: "Maven or Gradle"
  
  deployment:
    artifact: "JAR"
    server: "Embedded Tomcat"
  
  dependencies:
    - "spring-boot-starter-web"
    - "spring-boot-starter-data-jpa"
    - "spring-boot-starter-security"
    - "jakarta.validation"
    - "jackson-databind"
    - "lombok"

migration_strategy:
  approach: "Incremental"
  
  phases:
    - name: "Platform Upgrade"
      description: "Upgrade Java and Spring Boot (e.g., Java 11 → 17, Spring Boot 2.7 → 3.x)"
      order: 1
    
    - name: "Security Modernization"
      description: "Migrate Spring Security configuration (remove WebSecurityConfigurerAdapter, adopt SecurityFilterChain)"
      order: 2
    
    - name: "Frontend Separation (Optional)"
      description: "Extract React app and serve independently; configure CORS"
      order: 3
    
    - name: "Persistence Modernization"
      description: "Migrate javax.* to jakarta.*, update Hibernate to 6.x, adjust validation packages"
      order: 4
  
  parallel_running:
    duration: "2-3 months"
    strategy: "Blue-green with gradual traffic shift"
  
equivalents:
  spring_boot_2_to_3:
    "WebSecurityConfigurerAdapter": "@Bean SecurityFilterChain"
    "javax.validation": "jakarta.validation"
    "javax.persistence": "jakarta.persistence"
    "javax.servlet": "jakarta.servlet"
    "springfox (Swagger 2)": "springdoc-openapi"

challenges:
  - name: "Jakarta Namespace Migration"
    description: "Update imports from javax.* to jakarta.* across codebase"
    complexity: "medium"
  
  - name: "Spring Security 6 Changes"
    description: "Replace WebSecurityConfigurerAdapter with SecurityFilterChain; update authorization rules"
    complexity: "medium"
  
  - name: "JDK Upgrade Compatibility"
    description: "Ensure libraries and plugins support Java 17+"
    complexity: "medium"
  
  - name: "Frontend Separation"
    description: "Extract React from Spring Boot static resources and deploy separately"
    complexity: "medium"
  
  - name: "Swagger Migration"
    description: "Migrate from Springfox to Springdoc OpenAPI"
    complexity: "low"
```

---

#### `context/glossary.md`

```markdown
# Domain Glossary

## Java/Spring Boot Terms

**Spring Boot**: Opinionated framework for building production-ready Spring applications with minimal configuration.

**@RestController**: Annotation combining @Controller and @ResponseBody, indicating the class handles REST requests and returns JSON.

**@Service**: Spring annotation marking a class as a service layer component containing business logic.

**@Repository**: Spring annotation marking a class as a data access component (DAO).

**@Autowired**: Spring annotation for automatic dependency injection.

**@Entity**: JPA annotation marking a class as a database entity (table).

**JPA (Java Persistence API)**: Java specification for ORM (Object-Relational Mapping).

**Hibernate**: Most popular JPA implementation.

**DTO (Data Transfer Object)**: Object used to transfer data between layers, especially for API requests/responses.

**Thymeleaf**: Java template engine for server-side rendering of HTML.

**ApplicationContext**: Spring's IoC (Inversion of Control) container.

**Bean**: Object managed by Spring container.

---

## Optional: Python/FastAPI Terms (example target)

**FastAPI**: Modern, fast Python web framework for building APIs with automatic documentation.

**ASGI (Asynchronous Server Gateway Interface)**: Python standard for async web servers and applications.

**Uvicorn**: Lightning-fast ASGI server for Python.

**Pydantic**: Data validation library using Python type hints.

**SQLAlchemy**: Popular Python ORM (Object-Relational Mapping) library.

**Alembic**: Database migration tool for SQLAlchemy.

**Dependency Injection (Depends)**: FastAPI's system for injecting dependencies into route handlers.

**Path Operation**: FastAPI term for an API endpoint (route + HTTP method).

**Schema**: Pydantic model defining the structure and validation of request/response data.

**CRUD**: Repository pattern class implementing Create, Read, Update, Delete operations.

**async/await**: Python keywords for asynchronous programming.

---

## Migration Terms

**Monolith**: Single application containing all functionality (frontend, backend, database access).

**Separation of Concerns**: Design principle separating different aspects of the application.

**API-First**: Design approach where API is designed before implementation.

**Blue-Green Deployment**: Deployment strategy with two identical environments for instant rollback.

**Canary Deployment**: Gradual rollout to small percentage of users before full deployment.

**Feature Flag**: Configuration switch to enable/disable features without code deployment.

**Rollback**: Process of reverting to a previous version due to issues.

**Breaking Change**: Change that breaks backward compatibility with existing clients.

**API Versioning**: Maintaining multiple API versions simultaneously (v1, v2).

**Zero-Downtime Deployment**: Deploying without service interruption.

---

## Architecture Terms

**REST (Representational State Transfer)**: Architectural style for building web APIs.

**JSON (JavaScript Object Notation)**: Lightweight data interchange format.

**JWT (JSON Web Token)**: Compact token format for securely transmitting information.

**OAuth2**: Industry-standard protocol for authorization.

**CORS (Cross-Origin Resource Sharing)**: Security feature allowing/restricting resources from different origins.

**ORM (Object-Relational Mapping)**: Technique for converting between incompatible type systems (objects ↔ database tables).

**Middleware**: Software layer that processes requests/responses.

**Dependency Injection**: Design pattern providing dependencies from outside rather than creating them internally.

**Repository Pattern**: Abstraction layer between business logic and data access.

---

## Database Terms

**Migration**: Script that modifies database schema.

**Schema**: Structure of the database (tables, columns, relationships).

**Entity**: Object representing a database table row.

**Foreign Key**: Column referencing primary key of another table.

**Relationship**: Association between database tables (one-to-many, many-to-many, etc.).

**Transaction**: Unit of work that either completely succeeds or completely fails.

**Connection Pool**: Cache of database connections for reuse.

**Query Optimization**: Process of improving database query performance.

---

## Testing Terms

**Unit Test**: Test of individual component in isolation.

**Integration Test**: Test of multiple components working together.

**E2E (End-to-End) Test**: Test of complete user workflow.

**Mock**: Simulated object replacing real implementation for testing.

**Test Coverage**: Percentage of code executed by tests.

**Fixture**: Setup code that prepares test environment.

**Assertion**: Statement checking that actual result matches expected result.

---

## DevOps Terms

**CI/CD (Continuous Integration/Continuous Deployment)**: Automated pipeline for testing and deploying code.

**Docker**: Platform for containerizing applications.

**Container**: Lightweight, standalone package containing application and dependencies.

**Kubernetes (K8s)**: Container orchestration platform.

**Health Check**: Endpoint that verifies application is running correctly.

**Logging**: Recording application events for debugging and monitoring.

**Monitoring**: Observing application metrics and performance.

---

## Business Terms

**Technical Debt**: Code/architecture that needs refactoring but still works.

**POC (Proof of Concept)**: Small project to verify feasibility.

**MVP (Minimum Viable Product)**: Product with just enough features to satisfy early customers.

**Stakeholder**: Person with interest in the project (PM, engineering lead, customer, etc.).

**Acceptance Criteria**: Conditions that must be met for work to be considered complete.

**Epic**: Large body of work broken down into smaller stories.

**Story/User Story**: Feature described from user perspective.

**Sprint**: Fixed time period for completing work (usually 1-2 weeks).
```

---

#### `context/examples/spring_boot_controller.java`

```java
/**
 * Example Spring Boot REST Controller
 * 
 * This shows typical patterns used in Spring Boot applications
 * that are relevant for modernization or migration to a configured target.
 */

package com.example.app.controller;

import com.example.app.dto.UserRequest;
import com.example.app.dto.UserResponse;
import com.example.app.service.UserService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.validation.annotation.Validated;
import org.springframework.web.bind.annotation.*;

import javax.validation.Valid;
import java.util.List;

@RestController
@RequestMapping("/api/v1/users")
@Validated
public class UserController {

    private final UserService userService;

    // Constructor injection (preferred in Spring Boot)
    @Autowired
    public UserController(UserService userService) {
        this.userService = userService;
    }

    /**
     * Get all users with pagination
     * 
     * Migration notes:
     * - @GetMapping → @router.get()
     * - @RequestParam → Query parameters in FastAPI
     * - ResponseEntity → return type with status_code
     */
    @GetMapping
    @PreAuthorize("hasRole('ADMIN')")
    public ResponseEntity<List<UserResponse>> getAllUsers(
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "20") int size) {
        
        List<UserResponse> users = userService.getAllUsers(page, size);
        return ResponseEntity.ok(users);
    }

    /**
     * Get user by ID
     * 
     * Migration notes:
     * - @PathVariable → Path parameter in FastAPI
     * - ResponseEntity.notFound() → HTTPException with 404
     */
    @GetMapping("/{id}")
    public ResponseEntity<UserResponse> getUserById(@PathVariable Long id) {
        return userService.getUserById(id)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }

    /**
     * Create new user
     * 
     * Migration notes:
     * - @PostMapping → @router.post()
     * - @Valid → Pydantic model validation
     * - @RequestBody → Body(...) in FastAPI
     * - ResponseEntity.created() → status_code=201
     */
    @PostMapping
    public ResponseEntity<UserResponse> createUser(
            @Valid @RequestBody UserRequest request) {
        
        UserResponse created = userService.createUser(request);
        return ResponseEntity
                .status(HttpStatus.CREATED)
                .body(created);
    }

    /**
     * Update existing user
     * 
     * Migration notes:
     * - @PutMapping → @router.put()
     * - Combining path and body parameters
     */
    @PutMapping("/{id}")
    public ResponseEntity<UserResponse> updateUser(
            @PathVariable Long id,
            @Valid @RequestBody UserRequest request) {
        
        return userService.updateUser(id, request)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }

    /**
     * Delete user
     * 
     * Migration notes:
     * - @DeleteMapping → @router.delete()
     * - ResponseEntity.noContent() → status_code=204
     */
    @DeleteMapping("/{id}")
    @PreAuthorize("hasRole('ADMIN')")
    public ResponseEntity<Void> deleteUser(@PathVariable Long id) {
        boolean deleted = userService.deleteUser(id);
        return deleted ? 
                ResponseEntity.noContent().build() :
                ResponseEntity.notFound().build();
    }

    /**
     * Search users
     * 
     * Migration notes:
     * - Multiple @RequestParam → Query parameters with defaults
     * - Optional parameters handled via defaults
     */
    @GetMapping("/search")
    public ResponseEntity<List<UserResponse>> searchUsers(
            @RequestParam(required = false) String name,
            @RequestParam(required = false) String email,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "20") int size) {
        
        List<UserResponse> results = userService.searchUsers(name, email, page, size);
        return ResponseEntity.ok(results);
    }
}
```

---


### Skills Folder

#### `skills/README.md`

```markdown
# Skills

This folder contains **task-specific playbooks** that provide high-level guidance, hints, and best practices for specific types of work.

## Purpose

Skills offer:
- **High-level methodology** for approaching tasks
- **Tool combination recommendations** (which tools to use together)
- **Common pitfalls** to avoid
- **Best practices** and proven patterns
- **Output format** expectations

## What Skills Are

✅ Task-specific guidance and methodology hints
✅ Recommendations on approach ("start with X, consider Y")
✅ Suggestions for tool combinations
✅ Guardrails to prevent common mistakes
✅ Expected output structure and quality standards

## What Skills Are NOT

❌ NOT strict step-by-step instructions (agent should think independently)
❌ NOT general company knowledge (use `context/` for that)
❌ NOT agent role definitions (use `prompts/` for that)
❌ NOT code templates (use `context/examples/` for that)

## Philosophy: Playbooks, Not Scripts

Think of skills as **cookbooks** or **playbooks**:
- They provide proven approaches and recipes
- They warn about common mistakes
- They suggest what usually works well
- But the agent can adapt and deviate when it makes sense

The agent should still think, reason, and make decisions - skills just reduce the "thinking time" by providing guidance based on past experience.

## Structure

Each skill file focuses on one type of task:

- **java_to_python_analysis.md**: Analyzing Java code for Python migration
- **spring_boot_patterns.md**: Understanding Spring Boot patterns
- **frontend_separation_guide.md**: Separating bundled frontends
- **api_migration_playbook.md**: Migrating REST APIs

## How Skills Are Used

```python
# Agent loads skill for its specific task
with open("skills/java_modernization_analysis.md") as f:
    skill_guidance = f.read()

# Skill is combined with prompt and context
messages = [
    {
        "role": "system",
        "content": f"""
{system_prompt}

COMPANY CONTEXT:
{context}

TASK METHODOLOGY (Playbook):
{skill_guidance}

Remember: These are proven approaches and hints.
Use your judgment and adapt as needed.
"""
    }
]
```

## When to Update Skills

Update skills when:
- You discover better approaches
- Common mistakes are identified
- New tools become available
- Migration patterns evolve

Skills should evolve based on real migration experience.

## Best Practices

1. **Focus on "why" not just "what"**: Explain reasoning behind recommendations
2. **Include examples**: Show good and bad patterns
3. **Be specific**: "Check authentication code first" not "analyze the code"
4. **Warn about pitfalls**: Share lessons learned
5. **Keep it practical**: Focus on actionable guidance

## Related Folders

- **prompts/**: WHO the agent is, WHAT to do
- **context/**: General domain knowledge
- **skills/**: HOW to approach specific tasks (YOU ARE HERE)
- **tools/**: FUNCTIONS the agent can call
```

---

#### `skills/java_to_python_analysis.md` (Optional example target)

```markdown
# Java to Python Code Analysis Playbook

## Goal
Analyze Java/Spring Boot codebase to assess migration readiness to Python/FastAPI and identify specific challenges.

## Key Principles

### 1. Language Paradigm Differences
Java and Python have fundamental differences:
- **Static vs Dynamic typing**: Java requires compile-time types, Python uses runtime types (but FastAPI uses type hints)
- **Synchronous vs Asynchronous**: Java Spring Boot is traditionally synchronous, FastAPI is async-first
- **Verbosity**: Java is more verbose, Python is more concise
- **Object-Oriented**: Both support OOP, but Python is more flexible

### 2. Framework Paradigm Differences
Spring Boot vs FastAPI:
- **Dependency Injection**: Spring uses annotations (@Autowired), FastAPI uses function parameters (Depends)
- **Configuration**: Spring uses application.yml/properties, FastAPI uses Python modules
- **Decorators**: Spring uses @annotations, FastAPI uses Python @decorators
- **Async**: Spring has optional async support, FastAPI is async-native

---

## Recommended Analysis Approach

### Phase 1: Project Structure Analysis

**What to look for:**
- Maven/Gradle project structure
- Package organization (controller, service, repository pattern)
- Configuration files (application.yml, application.properties)
- Number of modules/subprojects

**Questions to answer:**
- Is this a monolith or microservices?
- How many REST controllers?
- How is business logic organized?
- Are there any Spring-specific features heavily used?

**Tool hints:**
- Start with project root structure
- Count .java files in key packages
- Identify entry point (main class with @SpringBootApplication)

### Phase 2: Controller/API Analysis

**Priority: HIGH** - This is the main interface

**What to look for:**
```java
@RestController
@RequestMapping
@GetMapping, @PostMapping, @PutMapping, @DeleteMapping
@PathVariable
@RequestParam
@RequestBody
@Valid
```

**For each controller, document:**
- Number of endpoints
- HTTP methods used
- Request/response patterns
- Validation requirements
- Security annotations (@PreAuthorize, @Secured)

**Migration complexity factors:**
- Simple CRUD: LOW complexity
- Complex request validation: MEDIUM complexity
- File uploads/downloads: MEDIUM complexity
- WebSockets or streaming: HIGH complexity

### Phase 3: Service Layer Analysis

**What to look for:**
```java
@Service
@Transactional
@Autowired
```

**Key questions:**
- How is business logic structured?
- Are services properly separated from controllers?
- Is there complex transaction management?
- Are there scheduled tasks (@Scheduled)?

**Migration notes:**
- @Service → Plain Python class
- @Transactional → async with db.begin()
- @Autowired → Depends() in FastAPI
- @Scheduled → APScheduler or Celery

### Phase 4: Data Access Analysis

**Priority: HIGH** - Database changes are risky

**What to look for:**
```java
@Repository
@Entity
@Table
@Id, @GeneratedValue
@Column
@ManyToOne, @OneToMany, @ManyToMany
JpaRepository, CrudRepository
@Query (JPQL)
```

**For each entity:**
- Table name
- Relationships complexity
- Custom queries (JPQL, native SQL)
- Indexes and constraints

**Migration complexity:**
- Simple entities (CRUD only): LOW
- Complex relationships: MEDIUM
- Custom JPQL queries: MEDIUM
- Native SQL: MEDIUM-HIGH
- Stored procedures: HIGH

### Phase 5: Security Analysis

**Priority: CRITICAL**

**What to look for:**
```java
Spring Security configuration
@PreAuthorize, @Secured, @RolesAllowed
SecurityConfig class
Authentication filters
JWT or session handling
CORS configuration
```

**Key migration points:**
- Spring Security → FastAPI OAuth2 + JWT
- Method security → Dependency injection
- Session management → JWT tokens
- Password encoding → passlib[bcrypt]

### Phase 6: Thymeleaf Template Analysis

**What to look for:**
```java
@Controller (not @RestController)
return "templateName"
Model.addAttribute()
th:* attributes in HTML files
```

**Important questions:**
- How many Thymeleaf templates?
- How complex are they?
- How much logic is in templates?
- Are they mixed with React components?

**Migration strategy:**
- Pure API endpoints replace template rendering
- Move all UI logic to frontend React app
- Identify data needed by each template → create API endpoint

### Phase 7: React Frontend Analysis

**What to look for:**
- `src/main/resources/static/` or similar
- package.json
- Webpack/Babel configuration
- How React app is built and bundled
- API calls within React (fetch, axios)

**Key questions:**
- Is React truly separate or tightly coupled?
- How does React call Spring Boot endpoints?
- Are there any server-side rendering patterns?
- What's the build process?

**Migration approach:**
- Extract React to separate repository
- Update API base URLs
- Configure CORS on FastAPI
- Deploy frontend separately (CDN, Nginx, etc.)

### Phase 8: Configuration Analysis

**What to look for:**
```yaml
# application.yml
server:
  port: 8080
spring:
  datasource:
    url: jdbc:postgresql://...
  jpa:
    hibernate:
      ddl-auto: validate
```

**Migration mapping:**
- `server.port` → Uvicorn configuration
- `spring.datasource` → SQLAlchemy connection string
- `spring.jpa` → Alembic migrations
- Profiles (dev/prod) → Environment variables

---

## Common Patterns to Identify

### Pattern 1: Constructor Injection
```java
@Service
public class UserService {
    private final UserRepository userRepository;
    
    @Autowired
    public UserService(UserRepository userRepository) {
        this.userRepository = userRepository;
    }
}
```
**Target equivalent (if applicable):** Example: FastAPI dependency function with Depends()

### Pattern 2: ResponseEntity
```java
return ResponseEntity.ok(data);
return ResponseEntity.status(HttpStatus.CREATED).body(data);
return ResponseEntity.notFound().build();
```
**Target equivalent (if applicable):** Example: return data with explicit status codes or raise framework-specific HTTP exceptions

### Pattern 3: Global Exception Handler
```java
@ControllerAdvice
public class GlobalExceptionHandler {
    @ExceptionHandler(ResourceNotFoundException.class)
    public ResponseEntity<Error> handleNotFound(ResourceNotFoundException ex) {
        // ...
    }
}
```
**Target equivalent (if applicable):** Example: framework-level exception handler registration

### Pattern 4: DTO Pattern
```java
public class UserRequest {
    private String name;
    private String email;
    // getters, setters
}
```
**Target equivalent (if applicable):** Example: declarative validation in the chosen framework

---

## Risk Assessment Framework

### Low Risk Indicators
- ✅ Simple CRUD operations
- ✅ Standard Spring Boot patterns
- ✅ Well-structured code (controller/service/repository)
- ✅ Minimal custom queries
- ✅ No complex transactions
- ✅ Standard REST APIs

### Medium Risk Indicators
- ⚠️ Complex JPA relationships
- ⚠️ Custom JPQL queries
- ⚠️ @Transactional with multiple operations
- ⚠️ Scheduled tasks
- ⚠️ File uploads/downloads
- ⚠️ Mixed Thymeleaf + React pages

### High Risk Indicators
- 🔴 Heavy Spring-specific features (AOP, custom scopes)
- 🔴 Native SQL with database-specific features
- 🔴 Stored procedures
- 🔴 WebSockets or SSE
- 🔴 Complex Spring Security configurations
- 🔴 Tight coupling between frontend and backend
- 🔴 No clear API boundaries

---

## Complexity Scoring

Calculate migration complexity (1-10 scale):

**Base Score:** 2 points

**Add points for:**
- +1 per 10,000 lines of Java code
- +1 per 20 REST endpoints
- +2 if complex JPA relationships exist
- +1 if extensive JPQL queries
- +2 if WebSockets or streaming used
- +1 if Thymeleaf heavily used
- +1 if React is tightly coupled
- +2 if custom Spring Security configuration
- +1 if scheduled tasks exist
- +1 per external integration

**Subtract points for:**
- -1 if test coverage > 70%
- -1 if well-documented
- -1 if modern Spring Boot (2.7+)
- -1 if clear layer separation

**Interpretation:**
- 1-3: Simple migration (1-2 weeks)
- 4-6: Moderate migration (1-2 months)
- 7-8: Complex migration (2-4 months)
- 9-10: Very complex (4+ months, consider phased approach)

---

## Output Format

Your analysis should produce:

### 1. Executive Summary
```
- Total lines of Java code
- Number of REST endpoints
- Number of database entities
- Overall complexity score (1-10)
- Estimated migration effort
- Top 3 risks
```

### 2. Detailed Analysis
```json
{
  "controllers": [
    {
      "name": "UserController",
      "endpoints": 5,
      "complexity": "low",
      "notes": "Standard CRUD, no special concerns"
    }
  ],
  "entities": [
    {
      "name": "User",
      "table": "users",
      "relationships": ["orders (OneToMany)"],
      "complexity": "low"
    }
  ],
  "security": {
    "type": "JWT",
    "complexity": "medium",
    "notes": "Custom JWT filter needs reimplementation"
  },
  "frontend": {
    "type": "React + Thymeleaf hybrid",
    "separation_needed": true,
    "complexity": "medium"
  }
}
```

### 3. Migration Recommendations
- Prioritized list of components to migrate
- Suggested migration phases
- Key risks and mitigation strategies
- Effort estimates by phase

---

## Common Pitfalls to Avoid

❌ **Don't underestimate async complexity**
Java Spring Boot is synchronous by default. Python FastAPI is async. This is a paradigm shift that affects:
- Database calls (must be await)
- External API calls
- File operations
- Any I/O

❌ **Don't ignore the frontend separation**
"Just migrate the backend" won't work if React is tightly coupled. Plan for frontend separation early.

❌ **Don't forget about database connection pooling**
Spring Boot's Hikari CP has defaults. FastAPI with SQLAlchemy needs explicit configuration.

❌ **Don't overlook Spring Boot "magic"**
Spring Boot auto-configuration does a lot behind the scenes. You'll need to explicit configure in FastAPI.

❌ **Don't ignore tests**
If the Java code lacks tests, factor in extra time for writing tests during migration (or accept higher risk).

---

## Tool Combination Hints

**For best results:**

1. **Start broad, then deep:**
   - First: Get file counts and structure
   - Then: Analyze each layer in detail

2. **Use file search effectively:**
   - Search for @RestController to find all APIs
   - Search for @Entity to find all models
   - Search for @Transactional to find transaction boundaries

3. **Check dependencies:**
   - Look at pom.xml or build.gradle
   - Identify Spring Boot starters used
   - Note any unusual dependencies

4. **Review tests:**
   - Tests reveal actual usage patterns
   - Show edge cases
   - Indicate code quality

5. **Check configuration:**
   - application.yml reveals architectural decisions
   - Profiles show environment differences
   - Look for feature flags or conditional configurations

---

## Final Checklist

Before completing analysis:

- [ ] Counted all REST endpoints
- [ ] Identified all database entities and relationships
- [ ] Assessed security implementation
- [ ] Evaluated frontend coupling
- [ ] Reviewed configuration files
- [ ] Checked for Spring-specific features
- [ ] Estimated complexity score
- [ ] Identified top risks
- [ ] Provided effort estimates
- [ ] Recommended migration phases
```

---

#### `skills/java_modernization_analysis.md`

```markdown
# Java/Spring Boot Modernization Analysis Playbook

## Goal
Assess a Java/Spring Boot codebase for modernization to current platform standards (e.g., Java 17+, Spring Boot 3.x, Spring Security 6). Produce a clear plan, tasks, risks, and acceptance criteria. Do not generate application code.

## Key Principles
- Incremental upgrades with functional parity
- Favor in-place changes before architectural moves
- Default target: Spring Boot modernization (configurable alternatives allowed)
- Preserve observability, security, and performance

## Recommended Analysis Approach

### 1) Inventory & Structure
- Build tool (Maven/Gradle), plugin versions, CI
- Java version currently used
- Modules/subprojects and inter-dependencies
- Package layout (controller/service/repository/model/config/security)

Deliverable: Project inventory and dependency map.

### 2) API Surface (Controllers)
Inspect:
```java
@RestController, @RequestMapping
@GetMapping/@PostMapping/@PutMapping/@DeleteMapping
@PathVariable, @RequestParam, @RequestBody, @Valid
```
Capture:
- Endpoint counts and auth requirements
- Validation (javax vs jakarta)
- Global exception handling

### 3) Security
Check:
- WebSecurityConfigurerAdapter usage (deprecated)
- Custom filters, JWT parsing
- Method security annotations

Modernize:
- SecurityFilterChain bean configuration
- Token lifetimes, password encoders
- CSRF posture (stateless vs stateful endpoints)

### 4) Persistence
Check:
- Entity models, relationships, cascades
- Hibernate version, dialects, naming strategies
- javax.* imports (migrate to jakarta.*)
- Transaction boundaries (@Transactional)

Modernize:
- Hibernate 6.x and jakarta namespaces
- Review Flyway/Liquibase scripts

### 5) Configuration & Ops
- application.yml property changes in Boot 3
- Profiles and env handling
- Logging/metrics/health endpoints
- OpenAPI (springdoc) configuration

### 6) Frontend Coupling
- Thymeleaf usage and complexity
- Bundled React under static/
- CORS needs and API base URL

Separate frontend when coupling is high; host via CDN.

### 7) Tests & CI/CD
- Coverage, flaky tests, build time
- Testcontainers/embedded DB usage
- Pipeline steps and quality gates

## Complexity Scoring (1–10)
Base 2, then add: +1 per 10k LOC, +1 per 20 endpoints, +2 complex JPA relations, +2 custom security, +1 extensive JPQL/native SQL, +1 heavy Thymeleaf, +1 external integrations. Subtract: -1 tests>70%, -1 good docs, -1 modern deps.

## Output
1. Executive summary (LOC, endpoints, entities, score, effort, top risks)
2. Detailed findings (controllers, persistence, security, config, frontend)
3. Phased plan with acceptance criteria and rollback

## Common Pitfalls
- javax → jakarta migration scope underestimated
- Security adapter removal and filter chain gaps
- Library incompatibilities (Java 17/Boot 3)
- Insufficient testing before rollout

## Checklist
- [ ] Inventory complete
- [ ] Controllers analyzed and secured
- [ ] Persistence/jakarta migration mapped
- [ ] Config/ops reviewed
- [ ] Frontend coupling assessed
- [ ] Complexity scored, risks listed
- [ ] Phased plan with rollbacks
```

#### `skills/spring_boot_patterns.md`

```markdown
# Spring Boot Pattern Recognition Guide

## Goal
Recognize common Spring Boot patterns and understand their equivalents or adaptations in the selected target (if migrating away from Spring Boot).

## Core Spring Boot Patterns

### Pattern 1: Layered Architecture

**Spring Boot Convention:**
```
controller/  → Handle HTTP requests
service/     → Business logic
repository/  → Data access
model/       → Domain entities
dto/         → Data transfer objects
config/      → Configuration classes
```

**Target Equivalent (if applicable):**
```
api/endpoints/  → Route handlers
services/       → Business logic
crud/           → Data access
models/         → SQLAlchemy models
schemas/        → Pydantic schemas
core/config.py  → Configuration
```

**Migration Note:** Structure is similar, but FastAPI doesn't enforce it. Maintain clear separation for maintainability.

---

### Pattern 2: Dependency Injection

**Spring Boot:**
```java
@Service
public class UserService {
    @Autowired
    private UserRepository repository;
    
    // Or constructor injection (preferred)
    public UserService(UserRepository repository) {
        this.repository = repository;
    }
}
```

**Example target (FastAPI):**
```python
# Define dependency
def get_user_crud(db: Session = Depends(get_db)) -> UserCRUD:
    return UserCRUD(db)

# Use dependency
@router.get("/")
async def get_users(
    crud: UserCRUD = Depends(get_user_crud)
):
    return await crud.get_all()
```

**Key Difference:** Spring uses IoC container, FastAPI uses function parameters.

---

### Pattern 3: Configuration Properties

**Spring Boot:**
```java
@ConfigurationProperties(prefix = "app")
public class AppConfig {
    private String name;
    private int maxUsers;
    // getters, setters
}

// application.yml
app:
  name: MyApp
  max-users: 100
```

**Example target (FastAPI):**
```python
# config.py
from pydantic import BaseSettings

class Settings(BaseSettings):
    app_name: str
    max_users: int = 100
    
    class Config:
        env_file = ".env"
        env_prefix = "APP_"

settings = Settings()

# .env file
APP_NAME=MyApp
APP_MAX_USERS=100
```

---

### Pattern 4: Exception Handling

**Spring Boot:**
```java
@ControllerAdvice
public class GlobalExceptionHandler {
    
    @ExceptionHandler(ResourceNotFoundException.class)
    public ResponseEntity<ErrorResponse> handleNotFound(
        ResourceNotFoundException ex
    ) {
        ErrorResponse error = new ErrorResponse(
            404,
            ex.getMessage()
        );
        return ResponseEntity.status(404).body(error);
    }
}
```

**Example target (FastAPI):**
```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

class ResourceNotFoundException(Exception):
    def __init__(self, message: str):
        self.message = message

@app.exception_handler(ResourceNotFoundException)
async def not_found_handler(
    request: Request,
    exc: ResourceNotFoundException
):
    return JSONResponse(
        status_code=404,
        content={"detail": exc.message}
    )
```

---

### Pattern 5: Request Validation

**Spring Boot:**
```java
public class CreateUserRequest {
    @NotNull
    @Size(min = 3, max = 50)
    private String name;
    
    @Email
    private String email;
    
    @Min(18)
    private Integer age;
}

@PostMapping
public User create(@Valid @RequestBody CreateUserRequest request) {
    // Validation automatic via @Valid
}
```

**Example target (FastAPI):**
```python
from pydantic import BaseModel, EmailStr, Field

class CreateUserRequest(BaseModel):
    name: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    age: int = Field(..., ge=18)

@router.post("/")
async def create_user(request: CreateUserRequest):
    # Validation automatic via Pydantic!
    pass
```

**Key Insight:** Both use declarative validation. FastAPI's is more Pythonic.

---

### Pattern 6: Database Transactions

**Spring Boot:**
```java
@Service
public class TransferService {
    
    @Transactional
    public void transfer(Long fromId, Long toId, BigDecimal amount) {
        Account from = accountRepo.findById(fromId)
            .orElseThrow();
        Account to = accountRepo.findById(toId)
            .orElseThrow();
        
        from.debit(amount);
        to.credit(amount);
        
        accountRepo.save(from);
        accountRepo.save(to);
        
        // Automatically committed or rolled back
    }
}
```

**Example target (FastAPI):**
```python
async def transfer(
    db: AsyncSession,
    from_id: int,
    to_id: int,
    amount: Decimal
):
    async with db.begin():  # Transaction starts
        from_account = await account_crud.get(from_id)
        to_account = await account_crud.get(to_id)
        
        if not from_account or not to_account:
            raise ValueError("Account not found")
        
        from_account.balance -= amount
        to_account.balance += amount
        
        await db.flush()
        # Automatically committed or rolled back on exception
```

---

### Pattern 7: JPA Relationships

**Spring Boot:**
```java
@Entity
public class User {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @OneToMany(mappedBy = "user", cascade = CascadeType.ALL)
    private List<Order> orders;
}

@Entity
public class Order {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @ManyToOne
    @JoinColumn(name = "user_id")
    private User user;
}
```

**FastAPI (SQLAlchemy):**
```python
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    orders = relationship(
        "Order",
        back_populates="user",
        cascade="all, delete-orphan"
    )

class Order(Base):
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    user = relationship("User", back_populates="orders")
```

---

### Pattern 8: Spring Security

**Spring Boot:**
```java
@Configuration
@EnableWebSecurity
public class SecurityConfig extends WebSecurityConfigurerAdapter {
    
    @Override
    protected void configure(HttpSecurity http) throws Exception {
        http
            .csrf().disable()
            .authorizeRequests()
                .antMatchers("/api/public/**").permitAll()
                .antMatchers("/api/admin/**").hasRole("ADMIN")
                .anyRequest().authenticated()
            .and()
            .oauth2ResourceServer()
                .jwt();
    }
}
```

**Example target (FastAPI):**
```python
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

async def get_current_user(
    token: str = Depends(oauth2_scheme)
) -> User:
    # Verify JWT token
    payload = jwt.decode(token, SECRET_KEY)
    user = await get_user_from_payload(payload)
    if not user:
        raise HTTPException(status_code=401)
    return user

async def require_admin(
    user: User = Depends(get_current_user)
) -> User:
    if not user.is_admin:
        raise HTTPException(status_code=403)
    return user

# Usage
@router.get("/public/hello")  # No auth
async def public_endpoint():
    return {"message": "Hello"}

@router.get("/protected")  # Auth required
async def protected_endpoint(user: User = Depends(get_current_user)):
    return {"user": user.email}

@router.get("/admin")  # Admin only
async def admin_endpoint(user: User = Depends(require_admin)):
    return {"admin": user.email}
```

---

## Advanced Patterns

### Pattern 9: Scheduled Tasks

**Spring Boot:**
```java
@Component
public class ScheduledTasks {
    
    @Scheduled(cron = "0 0 * * * *")  // Every hour
    public void hourlyTask() {
        // Do something
    }
    
    @Scheduled(fixedDelay = 5000)  // Every 5 seconds
    public void regularTask() {
        // Do something
    }
}
```

**FastAPI:**
```python
# Option 1: APScheduler
from apscheduler.schedulers.asyncio import AsyncIOScheduler

scheduler = AsyncIOScheduler()

@scheduler.scheduled_job('cron', hour='*')
async def hourly_task():
    # Do something
    pass

@scheduler.scheduled_job('interval', seconds=5)
async def regular_task():
    # Do something
    pass

scheduler.start()

# Option 2: Celery (for distributed tasks)
from celery import Celery

celery_app = Celery('tasks')

@celery_app.task
def hourly_task():
    # Do something
    pass
```

---

### Pattern 10: File Upload

**Spring Boot:**
```java
@PostMapping("/upload")
public String upload(@RequestParam("file") MultipartFile file) {
    String filename = file.getOriginalFilename();
    byte[] bytes = file.getBytes();
    // Save file
    return "File uploaded: " + filename;
}
```

**FastAPI:**
```python
from fastapi import UploadFile, File

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    contents = await file.read()
    # Save file
    return {"filename": file.filename}
```

---

## Migration Strategy by Pattern

### Easy Migrations (Direct Equivalents)
- ✅ Basic CRUD endpoints
- ✅ Request/response DTOs
- ✅ Simple validation
- ✅ Standard REST patterns

### Medium Migrations (Need Adaptation)
- ⚠️ Dependency injection (different paradigm)
- ⚠️ JPA relationships (similar but not identical)
- ⚠️ Transaction management (explicit in Python)
- ⚠️ Exception handling (different decorator syntax)

### Complex Migrations (Significant Rework)
- 🔴 Spring AOP (no direct equivalent)
- 🔴 Spring profiles (use environment variables)
- 🔴 Complex Spring Security configurations
- 🔴 Spring Cloud features (microservices patterns)
- 🔴 Custom Spring beans and scopes

---

## Recognition Checklist

When analyzing Spring Boot code, identify:

**Controllers:**
- [ ] @RestController classes
- [ ] @RequestMapping patterns
- [ ] HTTP method annotations
- [ ] Parameter annotations
- [ ] Response types

**Services:**
- [ ] @Service classes
- [ ] @Transactional methods
- [ ] Business logic complexity
- [ ] Dependency injections

**Repositories:**
- [ ] @Repository interfaces
- [ ] JpaRepository extensions
- [ ] Custom queries
- [ ] Query methods

**Entities:**
- [ ] @Entity classes
- [ ] Relationships
- [ ] Constraints
- [ ] Table mappings

**Configuration:**
- [ ] @Configuration classes
- [ ] @Bean definitions
- [ ] Property files
- [ ] Profiles

**Security:**
- [ ] SecurityConfig
- [ ] Authentication mechanisms
- [ ] Authorization rules
- [ ] JWT handling

---

## Output Template

For each pattern found, document:

```markdown
## [Pattern Name]

**Location:** [Package/Class]
**Complexity:** Low/Medium/High
**Spring Boot Implementation:**
[Brief description or code snippet]

**Target Equivalent (if applicable):**
[How to implement in the selected target]

**Migration Notes:**
- Key differences
- Gotchas to watch for
- Estimated effort

**Risk Level:** Low/Medium/High
```

---

## Common Mistakes

❌ **Assuming 1:1 mapping**
Not all Spring patterns have direct equivalents in other frameworks. Sometimes you need to rethink the approach.

❌ **Ignoring async implications**
Moving from sync to async affects everything. Plan for it when the selected target or chosen libraries introduce async.

❌ **Forgetting about startup/shutdown**
Spring Boot @PostConstruct and @PreDestroy need appropriate lifecycle handling (e.g., Spring Boot application lifecycle events or target framework lifespan hooks).

❌ **Overlooking auto-configuration**
Spring Boot's "magic" often needs explicit setup when moving away from Spring.
```

---

#### `skills/frontend_separation_guide.md`

```markdown
# Frontend Separation Guide

## Goal
Separate React frontend bundled with Spring Boot into an independent application that communicates via REST API.

## Current Architecture (Before Migration)

```
Spring Boot App (Monolith)
├── Backend (Java/Spring)
│   ├── REST Controllers
│   ├── Services
│   └── Repositories
├── Thymeleaf Templates (server-side rendering)
└── Static Resources (src/main/resources/static/)
    └── React App (bundled JavaScript)
        ├── bundle.js
        ├── styles.css
        └── assets/
```

**Characteristics:**
- Spring Boot serves both API and frontend
- React built with Webpack and placed in `static/`
- Single deployment artifact (JAR)
- Frontend and backend in same repository
- No CORS issues (same origin)

---

## Target Architecture (After Separation)

```
Backend API (Spring Boot or selected target)    Frontend App (React)
├── REST endpoints                 ├── React components
├── JSON responses only            ├── API client
├── No static files                ├── State management
└── CORS configured                └── Routing

Deployed separately:
- Backend: API server               - Frontend: CDN/Nginx
- URL: api.example.com              - URL: app.example.com
```

**Characteristics:**
- Complete separation
- Independent deployments
- CORS required
- API versioning
- Different domains/servers

---

## Analysis Phase

### Step 1: Understand Current Integration

**Questions to answer:**

1. **How is React bundled?**
   - Look for `webpack.config.js` or similar
   - Check `package.json` scripts
   - Find where build output goes

2. **How does React call backend?**
   ```javascript
   // Look for patterns like:
   fetch('/api/users')
   axios.get('/api/users')
   $.ajax({ url: '/api/users' })
   ```
   
3. **Are there Thymeleaf + React hybrids?**
   - Check `src/main/resources/templates/`
   - Look for `.html` files with `th:*` attributes AND React mounting points
   
4. **What's the build process?**
   ```bash
   # Typically something like:
   npm run build → webpack → output to src/main/resources/static/
   mvn clean package → includes static files in JAR
   ```

5. **Is there server-side data injection?**
   ```html
   <!-- BAD: Server-side variables in frontend -->
   <script>
       window.API_BASE = '[[${apiBase}]]';  // Thymeleaf
       window.USER = '[[${user}]]';
   </script>
   ```

---

### Step 2: Identify Separation Challenges

**Challenge Matrix:**

| **Aspect** | **Easy** | **Medium** | **Hard** |
|------------|----------|------------|----------|
| API calls | `/api/users` → `https://api.example.com/api/users` | Mix of relative and absolute URLs | API calls embedded in Thymeleaf |
| Authentication | JWT tokens in localStorage | Session cookies | Spring Security session with CSRF |
| Routing | React Router client-side | Some Thymeleaf routes, some React | Heavy Thymeleaf with React islands |
| Configuration | Environment variables | Mix of server and client config | Server-injected variables |
| Build process | Standard npm build | Custom Webpack with Java integration | Maven plugin
