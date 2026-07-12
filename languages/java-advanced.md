# Java Advanced Security

Load this module when Java code uses deserialization, JNDI, XML parsers, expression engines, reflection, or polymorphic type handling.

## Deserialization

High-value anchors:

- `ObjectInputStream.readObject` and custom `readObject` methods
- `XMLDecoder`
- XStream `fromXML`
- Apache Commons `SerializationUtils.deserialize`
- RMI, JMX, or HTTP inputs decoded into Java objects

Verification:

- Identify the serialized-data boundary and attacker control.
- Check `ObjectInputFilter`, class allowlists, and effective filter scope.
- Review available gadget-bearing dependencies using current resolved versions and advisories.
- Do not infer safety from a blacklist or a wrapper name.

## JSON and YAML Polymorphism

High-value anchors:

- Jackson default typing and `@JsonTypeInfo` using class names
- Fastjson AutoType or custom type resolution
- SnakeYAML constructors capable of arbitrary type creation
- framework message converters accepting external type metadata

Verification:

- Determine which parser and configuration are active.
- Trace external type identifiers to class resolution.
- Check allowlists, safe modes, and version-specific behavior against current project evidence.
- Treat an unverified dependency version as a limitation, not a confirmed CVE.

## JNDI

High-value anchors:

- `InitialContext.lookup`
- JNDI names built from requests, headers, configuration, or stored data
- user-influenced JDBC, LDAP, RMI, or naming-provider URLs
- data-source factories and remote registry access

Verification:

- Trace the complete lookup name and provider configuration.
- Distinguish local fixed resource lookup from externally controlled naming.
- Check runtime and library restrictions using current deployment evidence.

## XML External Resolution

Review all active parser factories, including:

- `DocumentBuilderFactory`
- `SAXParserFactory`
- `XMLInputFactory`
- `SAXReader` and `SAXBuilder`
- `TransformerFactory`, schema, and XPath loaders

Verify DTD handling, external general and parameter entities, external schemas, XInclude, and resolver behavior on the parser actually used. A single defensive flag is not proof that every external-resolution path is disabled.

## Expression and Script Engines

High-value anchors:

- SpEL, OGNL, MVEL, JSP EL, and template evaluation
- JSR-223 `ScriptEngine`
- Groovy evaluation or compilation
- dynamic `StringSubstitutor` interpolation
- expressions stored in configuration or a database

Trace whether external data becomes expression source, variable names, method names, or evaluation context objects. Restricting values is insufficient when the expression itself is controllable.

## Reflection and Dynamic Dispatch

High-value anchors:

- `Class.forName` and custom class loaders
- controllable `getMethod`, `getDeclaredMethod`, or `Method.invoke`
- bean lookup by external string
- plugin loading and service-provider discovery

Determine whether class, method, bean, or plugin identifiers cross a trust boundary. Record unresolved reflection targets as broken data-flow boundaries.

## Dynamic SQL

Review Java-specific structural SQL construction:

- MyBatis `${}` substitutions
- wrapper `apply`, `last`, or raw fragment APIs
- HQL/JPQL/native-query string construction
- dynamic identifiers such as tables, columns, ordering, and limits

Load the SQL injection domain module for validation. Parameterized values do not protect structural query fragments.

## Candidate Discovery

Use the APIs and behaviors above as semantic anchors. Prefer call hierarchy, type information, framework configuration, and project analyzers over a fixed regular-expression list. Expand from each anchor to project wrappers and validate it with the relevant domain module.
