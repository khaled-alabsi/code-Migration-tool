# Company Coding Standards (Sample)

## Java/Spring Boot
- Constructor injection preferred
- Thin controllers, business logic in services
- Use DTOs for API requests/responses
- Global exception handling via @ControllerAdvice
- Spring Security for authn/authz; JWT recommended
- Externalize configuration (application.yml, env)

## Testing
- Unit tests for services/business logic
- Integration tests for REST endpoints
- Aim for 80%+ coverage

## Deployment & Ops
- Blue/green or canary deployment
- Structured logging, metrics/health endpoints
- Alerting for critical errors

## Security
- HTTPS only
- No secrets in code or logs
- Follow OWASP Top 10

