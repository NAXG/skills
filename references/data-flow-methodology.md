# Data-Flow Analysis

Use data-flow analysis to determine whether external influence reaches a security-sensitive operation despite applicable controls.

## Model

```text
Source -> Propagation -> Security Controls -> Sink or Impact Point
```

- **Source**: request, message, file, environment, stored data, IPC, public API argument, or another attacker-influenced value.
- **Propagation**: assignments, returns, object fields, collections, serialization, storage, callbacks, and cross-service boundaries.
- **Security controls**: validation, encoding, parameterization, allowlists, authorization, normalization, type restrictions, and configuration.
- **Sink or impact point**: interpreter, query, command, file, network request, parser, renderer, security decision, or state mutation.

## Procedure

1. Read the sensitive operation and identify the exact influential argument or state.
2. Trace backward through callers, assignments, and boundaries to determine its origin.
3. Trace forward from the external boundary when aliases or transformations are unclear.
4. Record every relevant security control and evaluate it for this sink context.
5. Confirm runtime selection and configuration when multiple implementations exist.
6. Classify the candidate as confirmed, rejected, or unresolved.

Direct paths are valid. Do not require an arbitrary number of call levels.

## Control Evaluation

Controls are sink-specific:

- SQL: parameterize values and allowlist structural identifiers.
- Commands: avoid shell interpretation; constrain executable and arguments.
- Files: normalize against an allowed root and account for links and archive entries.
- Requests: constrain protocol, destination, resolved address, and redirects.
- HTML: encode for the exact HTML, attribute, URL, CSS, or JavaScript context.
- Deserialization: constrain types and disable unsafe external resolution.
- XML: disable DTD and external entity or schema resolution as appropriate.
- Authorization: enforce the action and resource scope at the effective decision point.

A control name, helper name, or comment is not proof. Read its implementation or effective configuration.

## Broken Boundaries

When reflection, dynamic dispatch, callbacks, generated code, external libraries, or unavailable services prevent completion:

- record the last verified and first unavailable node;
- explain why the boundary matters;
- avoid assuming safe or unsafe behavior;
- cap confidence and include the limitation in the report.
