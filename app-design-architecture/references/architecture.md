# Product and software architecture

## Information architecture

List entities, tasks, priorities, navigation structure, screen map, and states. Map the main flow and recovery paths. Ensure area names match tasks, users can go back, and critical actions have context. Present a text map or simple diagram if useful.

## Technical options

Inspect and reuse the existing stack. Choose architecture proportional to requirements and team; a modular monolith may be preferable to distributed services. Record context, decision, alternatives, consequences, and review trigger. Do not adopt libraries or services by default.

Separate responsibilities without empty layers:
1. **Presentation:** screens, navigation, accessible components, and tokens; do not concentrate business rules in handlers.
2. **State and application:** local state when sufficient; shared or remote state when needed; model loading, updates, errors, and stale data.
3. **Domain:** entities, rules, and validations independent of UI details where feasible.
4. **Data and infrastructure:** API/repository contracts, persistence, network, cache, external services, and safely translated errors.

Dependency direction should favor stable domain rules. Do not duplicate data without a synchronization policy. For existing apps, preserve public contracts and evolve incrementally.

## Contracts and operations

- Document entities, identifiers, invariants, validation, units, and relationships. Define the source of truth and data lifecycle.
- For each critical operation: inputs, outputs, authentication/authorization, server-side validation, errors, timeout, idempotency when applicable, safe retry, and offline/conflict states as appropriate.
- Collect only necessary data, restrict access, protect secrets on the server, define retention/deletion, and avoid exposing PII in logs. Describe regulatory requirements as risks to validate, not legal advice.
- Include useful traceability without sensitive data, failure handling, migrations/backups for persistent data, and rollback as needed.
- Set a platform-appropriate performance budget and measure before claiming improvement. Consider slow networks, bundle size, rendering, and device resources.

## Recovery contract

For critical operations, model distinguishable states: not started, pending, confirmed, definitive failure, and unknown outcome, as appropriate to the domain. A timeout does not determine the outcome. When supported by the service, use an idempotency key per logical operation and check status using the same reference before allowing a retry that might duplicate the effect. Preserve drafts only where permitted; do not persist secrets or unnecessary sensitive data. Test return after closing, reloading, or losing network access without inventing confirmation or losing recoverable progress. Use the same rule and source for limits, periods, and renewal across screens. See `perceived-quality.md` for interaction criteria.

## Contracts for widgets, activities, and notifications

Do not duplicate domain rules across surfaces. Model a compact state derived from the source of truth, with version, update time, and validity. Handle repeated or out-of-order events, activity termination, access revocation, and action destinations without a valid session. Prefer native integration and updates compatible with actual platform limits. Do not cache personal information unnecessarily. See `surfaces-and-notifications.md` for product and acceptance criteria.

## Real and simulated features

Maintain, proportional to scope, the reality matrix defined in `mobile-prototypes-and-evaluation.md`: promise, data source, behavior, persistence, security, test, and status. Isolate fictional data and simulated services; distinguish local persistence from synchronization. Apparent authentication does not protect resources: claim real authentication only when the contract and verification match the environment. External operations require appropriate integrations, authorized environments, and failure handling; do not present a fictional action as a real operation.

## Risk-based testing

Prioritize unit tests for rules and validation, integration tests for data boundaries, and end-to-end tests for essential journeys when infrastructure allows. Include accessibility tests and error cases. Define test environment and data; mocks do not prove real integration. Record actual execution and outstanding work.
