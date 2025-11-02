# Java/Spring Boot Modernization Analysis Playbook

Goal: assess a Java/Spring Boot codebase for modernization to Java 17+ and Spring Boot 3.x (default target). Produce plans/tasks, risks, and acceptance criteria; no code generation.

Phases:
1) Inventory & structure (modules, plugins, versions)
2) API surface (controllers, validation, exceptions)
3) Security (adapter removal, JWT, method security)
4) Persistence (jakarta migration, Hibernate 6.x)
5) Config & ops (actuator, logging, springdoc)
6) Frontend coupling (Thymeleaf/React) and separation plan
7) Tests & CI/CD readiness

Complexity scoring: base 2; add +1 per 10k LOC, +1 per 20 endpoints, +2 complex JPA, +2 custom security, +1 extensive JPQL/native, +1 heavy Thymeleaf; subtract -1 tests>70%, -1 good docs.

Deliverables: executive summary, detailed findings, phased plan, rollback strategy, acceptance criteria.

