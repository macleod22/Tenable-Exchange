# Exchange submission checklist

This folder contains a draft listing, not an accepted or validated Exchange entry.

1. Obtain authorization to publish the workflow and release it under MIT.
2. Create a new public repository owned by your personal GitHub account. Upload only this skill's source files, not private inputs, reports, credentials or historical project files. Inspect all git history for secrets.
3. Test the skill in Claude Code using synthetic data. Confirm that the listed platform works before submitting.
4. Follow https://exchange.tenable.com/contributing/ and https://github.com/tenable/cyberagents-exchange/blob/main/CONTRIBUTING.md. The official submission builder is recommended.
5. For manual submission, fill in your real GitHub username, repository URL, submission date and actual agreement acceptance timestamp in the example listing. Review the agreement yourself. Check the current validator vocabulary and schema; no HaloITSM integration value is asserted here because the workflow uses exported CSVs, not a live integration.
6. Copy the completed listing to `skills/vulnerability-remediation-orchestrator.md` in a fork of the Exchange repository on branch `add-vulnerability-remediation-orchestrator`. Run the current repository validator as documented there. Open a PR titled `Add listing: Vulnerability Remediation Orchestrator` only after reviewing the exact content and accepting the agreement. Include the required acceptance statement in the PR.

Do not publish placeholders, claim vetting, add the listed badge before acceptance, or submit private scan data. The ZIP is a source distribution, not a direct Exchange upload.
