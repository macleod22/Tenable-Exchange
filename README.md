# Vulnerability Remediation Orchestrator

An instruction-driven Agent Skill for reconciling Tenable vulnerability exports with HaloITSM ticket exports, grouping remediation and preparing auditable action packages. No live API client is bundled.

## Prerequisites and installation
Use an Agent Skills-capable assistant with local file access and Python 3. Install `openpyxl` for the optional attachment formatter (`python -m pip install openpyxl`). For Claude Code, copy this directory into `.claude/skills/vulnerability-remediation-orchestrator/` in your project and invoke `/vulnerability-remediation-orchestrator`. Other compatible hosts may import the skill directory. Platform-specific end-to-end execution has not been tested.

## Run
Provide current Tenable ZIP/CSV, Halo ticket CSV, optional prior comparable scan, inventory and assessment evidence. Request a weekly vulnerability review. Configure local exclusions, patch windows and routing in the prompt or a private policy file. Never commit real inputs or generated reports. The assistant follows SKILL.md and references to generate drafts, not live writes.

## Outputs
New tickets, updates, conditional closures, holds, review items, action index, checklist and separate raw evidence. The optional formatter converts a normalized seven-column CSV to XLSX: `python scripts/format_attachment.py input.csv output.xlsx`. It does not deduplicate or infer versions; the assistant performs that analysis.

## Data flows and limitations
The bundled formatter reads and writes local files only, with no network calls. The assistant may consult public vendor advisories and CISA KEV using public identifiers only; never transmit private asset data or credentials. Any future authorized API access requires separately configured connectors, verified permissions and explicit approval for writes. Missing evidence, incomplete scans and unknown ticket status require qualification. No Hexa MCP integration is implemented. No automatic ticket creation, scheduling, or closure. Review all generated actions before use. Keep sensitive inputs out of public repositories and use only an approved assistant environment.

## License
MIT license proposed for release, subject to rights-holder approval before publication.

## Local test and Exchange submission
Run `python -m pip install -r requirements.txt` and `python -m unittest discover -s tests` to test the local formatter with synthetic data. This is not an end-to-end agent test. See `submission/README.md` for the Exchange publication workflow and the draft listing. Do not submit the example listing until the placeholders are replaced and the platform is tested. No outbound calls are made by the bundled code; the assistant host itself processes supplied data under its own policies.

Team members: Aaron Wooten, Shawn Hawken, Vernon Tolbert
