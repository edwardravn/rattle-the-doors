# Changelog

All notable changes to the book are recorded here. Versions follow the date of publication.

## 1.0.1 — 29 December 2026

- Corrected and expanded the technical guidance following further reviews.

## 1.0 — December 2026

First public edition: 24 chapters in nine parts, two appendices, a glossary and sources, checked against public ServiceNow documentation for the Australia release family (Brazil arriving).

- **Foundations and the client side:** why the browser is not a security boundary; rules of engagement for safe, authorised testing; proving UI policies and client scripts protect nothing.
- **The front door:** public pages, portals and widgets; UI pages, UI macros and Jelly (escaping, URL parameters, processing scripts, direct reachability, macros).
- **Access control:** ACL evaluation and how ACLs fail open; custom tables and field-level gaps; inference, Count(er) Strike (CVE-2025-3648) and query ACLs.
- **The call surface:** client-callable Script Includes; Scripted REST and the Table API; GraphQL; AI agents and assistants (invocation and channels, identity and role masking, tools, teams and discovery, who can build agents, what agents read, data leaving and outside tools, logs and limits).
- **Roles, properties and the rest:** least privilege, bottom-up role-tree escalation and who can write code (including the Scripting Governance Tool and AI build roles); system properties and hardening (SSO side door, switchable auditing, XML external entities, the SIEM side of log export); keys, certificates and secrets (module access policies, post-quantum readiness, the Column Level Encryption end of support, hard-coded secrets); MID Servers, the ECC queue and listeners; a field guide to other misconfigurations.
- **The boundaries between controls:** Workflow Studio and privileged automation; UI Builder, workspaces and data resources; Domain separation and cross-domain security; Foundational data and approval integrity; Outbound integrations and server-side request security.
- **Putting it together:** building with AI without reopening the doors (briefing, containing, independent review, deterministic checks, security tests and release controls for AI-written code, with a house rules file and a reviewer prompt); a door-by-door configuration-security review, a first 90 days on an inherited instance, and interview practice.
- **Reference:** how GraphQL queries work, a browser-console proving toolkit, glossary and sources.
