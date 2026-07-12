# Attack Surface Mapping

Map the project before searching for vulnerabilities. Reconnaissance identifies where external influence and security decisions enter the system.

## Contents

- Project and module inventory
- Entry points and trust boundaries
- Authentication and authorization controls
- Dependencies and unavailable source
- Project-type adaptations
- Completion criteria

## Project and Module Inventory

Inspect build files, dependency manifests, directory structure, configuration, and framework signatures.

Record:

```text
project_inventory:
  languages: [{name, evidence}]
  frameworks: [{name, evidence, confidence}]
  modules: [{path, role}]
  configuration_roots: [{path, environment}]
  generated_or_vendor_paths: [{path, treatment}]
```

Include application modules, plugins, background workers, scheduled jobs, message consumers, build automation, and deployment configuration when present.

## Entry Points and Trust Boundaries

Enumerate entry points using framework metadata, route registration, annotations, configuration, language-aware tools, or direct code reading. Text search may assist but is not sufficient by itself.

Include applicable boundaries:

- HTTP, WebSocket, SSE, RPC, and gRPC
- CLI commands and local IPC
- message queues and asynchronous consumers
- scheduled jobs and webhook handlers
- file import, deserialization, and configuration loading
- public library APIs

```text
entrypoint_matrix:
  - interface: {path, topic, command, method, or exported API}
    type: {HTTP | RPC | MQ | CLI | SCHEDULED | FILE | PUBLIC_API}
    handler: {file:line}
    input_boundary: {request, message, file, environment, caller}
    security_control: {file:line or unknown}
```

## Authentication and Authorization Controls

In full mode, identify the effective control chain for sensitive endpoints and operations.

```text
control_matrix:
  - operation: {endpoint or sensitive action}
    handler: {file:line}
    authentication: {control file:line | public | unknown}
    authorization: {role, policy, ownership check, or unknown}
    resource_scope: {tenant, owner, global, or unknown}
```

Determine controls from middleware, filters, decorators, interceptors, policies, service checks, and data-layer constraints. Do not infer `public` from a missing annotation without reviewing global controls.

## Dependencies and Unavailable Source

Read manifests and lock files. Record exact resolved versions when available.

```text
dependency_inventory:
  manifests: [{path}]
  resolved_dependencies: [{name, version, security_role}]
  unavailable_security_components: [{name, version, role}]
  advisory_status: {checked | unavailable | not_requested}
```

Do not classify a version as vulnerable from a static table in this Skill. Use current project tooling or advisory sources. If unavailable, report that dependency vulnerability status was not verified.

## Project-Type Adaptations

### Libraries

Use exported public APIs as entry points. Authentication and endpoint authorization may be N/A, but unsafe parsing, file, network, crypto, concurrency, and dependency behavior may still apply.

### Minimal Projects

Default to quick mode only when the user did not choose a mode. A small security-critical library may still require full mode.

### Mixed-Language Projects

Map language boundaries and serialized, RPC, FFI, or shared-storage transitions. Partition delegated work along independent boundaries without splitting a data flow.

### Generated or Vendor Code

Record whether it is audited, excluded, or treated as an unavailable boundary. Do not silently count excluded code as reviewed.

## Completion Criteria

Reconnaissance is complete when:

- the primary languages, frameworks, modules, and configurations have evidence;
- at least one concrete entry point or exported API is identified when the project exposes one;
- security-control locations are known or marked unknown;
- dependency manifests and unavailable source boundaries are recorded;
- the module-routing decision can be made.

An empty category is valid when architecture evidence explains why it is empty. Repeating searches without new evidence does not improve reconnaissance.
