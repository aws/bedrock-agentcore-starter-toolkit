# Changelog

## [0.3.15] - 2026-12-11

Final release. The Starter Toolkit is deprecated and archived. Use the AgentCore CLI (https://github.com/aws/agentcore-cli) and the AgentCore Python SDK.

## [0.3.14] - 2026-10-06

### Changes

- fix: harden generated configuration handling (#585) (38545b1)
- chore: bump version to 0.3.13 (#577) (c5e1e2e)

## [0.3.13] - 2026-09-15

### Changes

- fix(runtime): bump aws-opentelemetry-distro to >=0.18.0 so unified-telemetry traces render in CloudWatch (#576) (759258c)
- ci: use dedicated release runners (#573) (5e8a1c9)
- chore: bump version to 0.3.12 (#572) (39c957e)

## [0.3.12] - 2026-08-19

### Changes

- fix: add input validation to memory fields (#571) (e3fe8a2)
- fix: validate trust policy on automanaged execution role (#570) (be24ff2)
- chore: bump version to 0.3.11 (#555) (d149aa8)

## [0.3.11] - 2026-07-28

### Changes

- fix: update execution role policies for runtime, gateway, and evaluation (#554) (98bf2f8)
- docs: make deprecated docs build redirect-only so deploy stops failing (#551) (4f90432)
- docs: deprecate GitHub Pages site via mkdocs-redirects (#550) (cb3e17f)
- chore(deps-dev): bump wheel from 0.45.1 to 0.46.2 (#538) (9b1f1c2)
- chore(deps): bump soupsieve from 2.8 to 2.8.4 (#539) (bde62f0)
- chore(deps): bump mcp from 1.20.0 to 1.23.0 (#537) (0437e15)
- chore(deps): bump pyjwt from 2.10.1 to 2.13.0 (#527) (8e36797)
- chore(deps): bump starlette from 0.50.0 to 1.3.1 (#529) (7b1f8ce)
- chore(deps): bump cryptography from 46.0.3 to 48.0.1 (#528) (70294b5)
- chore(deps): bump python-multipart from 0.0.20 to 0.0.31 (#530) (f5342f6)
- chore(deps): bump urllib3 from 2.5.0 to 2.7.0 (#536) (197887d)
- chore: bump version to 0.3.10 (#531) (e08dc91)

## [0.3.10] - 2026-06-30

### Changes

- fix(ci): prevent script injection in GitHub Actions workflows (#525) (e9de14e)
- fix(cli): re-emit deprecation recommendation after high-output commands + add uninstall command (#520) (881004a)
- Revise CLI recommendation in README (#519) (d238a77)
- feat(workflows): add closed-PR comment redirect (#517) (0e1cad2)
- chore: replace all github.token/GITHUB_TOKEN with GitHub App token (#513) (5fae651)
- chore: bump version to 0.3.9 (#516) (77cf62e)

## [0.3.9] - 2026-05-12

### Changes

- fix(import-agent): create gateway Lambda before targets and handle string apiSchema (#515) (3216fc8)
- chore: bump version to 0.3.8 (#514) (550bddf)

## [0.3.8] - 2026-05-12

### Changes

- fix: update Discord invite link to strands community (#512) (abeeb3e)
- Release v0.3.7 (#511) (2d3cb0d)

## [0.3.7] - 2026-05-05

### Changes

- feat: add deprecation banner recommending AgentCore CLI (#507) (#508) (#510) (c7c836d)
- fix: log Transaction Search PENDING status + add missing traces delivery in direct-code-deploy (#506) (419c267)
- fix: update download instructions to include correct npm package (#505) (8231e3f)
- chore: bump version to 0.3.6 (#504) (0f350f2)

## [0.3.6] - 2026-04-22

### Changes

- fix: modify execution role naming and disallow codebuild for govcloud (#503) (af69275)
- chore: bump version to 0.3.5 (#501) (f4d318b)

## [0.3.5] - 2026-04-10

### Changes

- fix: update IAM trust policies (#500) (9b5bd36)
- chore: bump version to 0.3.4 (#495) (4b9387f)

## [0.3.4] - 2026-03-30

### Changes

- chore: modify execution role templates to support multiple partitions (#485) (2d5dbff)
- fix: block minor and major releases, allow only patch (#494) (87aeae6)
- feat: added GT support to Evaluations (#493) (d879b87)
- docs: change banner color to warning yellow/amber (#491) (00a8fef)
- fix: remove broken CDK basic-runtime doc includes (#490) (8a2c4d6)
- docs: recommend AgentCore CLI for new projects (#489) (0fbfa95)
- feat(create): add --memory flag for non-interactive mode (#484) (56af283)
- Add CRT extra to botocore dependency (#465) (c7e38e2)
- chore: bump version to 0.3.3 (#481) (1d53aad)

## [0.3.3] - 2026-03-11

### Changes

- feat: add AG-UI protocol support to starter toolkit (#480) (d40c0cf)
- Fix memoryStrategyId field name in modifyMemoryStrategies payload (#479) (88f8317)
- Add boto3 and botocore to generated project deps for Bedrock provider (#478) (fcad8de)
- Fix --ecr with repository name only causing empty repositoryName (#477) (07b3107)
- Fix duplicate ECR Repository text in configuration success pane (#476) (75515fc)
- Fix hardcoded shebang paths in packaged dependency scripts (#475) (f7f1cd9)
- Add daily Slack notification for open PRs (#473) (a9062d3)
- chore: bump version to 0.3.2 (#470) (703006f)

## [0.3.2] - 2026-03-04

### Changes

- Improve error messages for auth failures during invoke (#469) (9762551)
- chore: bump version to 0.3.1 (#467) (dccdb42)

## [0.3.1] - 2026-03-03

### Changes

- Policy in AgentCore GA (#466) (0aecfb6)
- chore: bump version to 0.3.0 (#459) (9cfc3b2)

## [0.3.0] - 2026-02-17

### Changes

- Add missing comma in @requires_access_token parameters (#458) (260d94f)
- feat(memory): add interactive TUI browser for exploring memory content (#451) (10bb727)
- fix: format long line and fix broken integ test (#455) (a71ab6f)
- Update README to remove subtitle and add note (#454) (074456a)
- updated quick start instructions (#306) (f3eedb8)
- chore: bump version to 0.2.10 (#450) (2fe9d84)

## [0.2.10] - 2026-02-03

### Changes

- fix: export Memory class from package root (#449) (819193a)
- fix: pass session_id to dev server in invoke --dev mode (#448) (01808f8)
- Add trailing slash to namespace strings (#440) (3b4eafb)
- fix: bump minimum typer version to 0.19.0 (#421) (6cff769)
- fix: add UTF-8 encoding to template file writes for Windows compatibility (#443) (563bfa3)
- fix: Retrieval Config in Strands Templates (#446) (4fec9b7)
- chore: bump version to 0.2.9 (#445) (195109a)

## [0.2.9] - 2026-02-02

### Changes

- Fix/cdk template memory and permissions (#444) (ca6b95c)
- fix: escape special characters in Slack notification payload (#441) (782b7d2)
- fix(configure): infer language from entrypoint extension before packa… (#439) (057a17e)
- feat: add Slack notification workflow for new issues (#437) (1be8f12)
- chore: bump version to 0.2.8 (#435) (f727b3d)

## [0.2.8] - 2026-01-23

### Changes

- feat(memory): add memory visualization CLI commands (#434) (7c23ffd)
- fix(typescript): exclude node_modules from S3 upload and simplify Dockerfile (#433) (777e61e)
- chore: bump version to 0.2.7 (#432) (ed5a870)

## [0.2.7] - 2026-01-20

### Changes

- feat(runtime): Add TypeScript/Node.js container deployment support for Runtime (#429) (4260dc5)
- fix: update 'agentcore launch' to 'agentcore deploy' in Next Steps messages (#424) (b65a330)
- chore: bump version to 0.2.6 (#425) (11855b7)

## [0.2.6] - 2026-01-13

### Changes

- fix: agent version isolation - use unique image tags instead of :latest (#422) (efda1bc)
- Policy docs: enhance llms.txt policy headings with comprehensive descriptions (#419) (ab10f84)
- MCP Server docs add terraform and evaluation quickstart to mcp (#418) (679b83f)
- chore: bump version to 0.2.5 (#408) (165496e)

## [0.2.5] - 2025-12-13

### Changes

- fix: preserve file permissions in deployment zip (#407) (1ede0f4)
- chore: bump version to 0.2.4 (#405) (cf174b7)

## [0.2.4] - 2025-12-10

### Changes

- fix: resolve double-encoded execution policy causing MalformedPolicyDocument (#403) (#404) (d2eb189)
- chore: bump version to 0.2.3 (#401) (d64b571)

## [0.2.3] - 2025-12-09

### Changes

- feat: Printing localhost and local network addresses for local dev commands (#400) (1defa9b)
- fix: container building doesn't work when dependencies are in a subdirectory (#399) (0f13f6e)
- fix: Scoping down policy statements (#394) (e548fc7)
- chore: bump version to 0.2.2 (#393) (4280c41)

## [0.2.2] - 2025-12-04

### Changes

- feat(identity): Add AWS JWT federation support for  M2M auth (#382) (2b492c6)
- docs: add WebSocket bi-directional streaming to runtime overview (#392) (b8fa78c)
- Add require aws creds decorator to policy cli commands (#391) (cd3758b)
- add aws docs link in quickstart guides for Runtime, Identity, Policy, Observability, Memory (#389) (52cf2ed)
- chore: bump version to 0.2.1 (#390) (c4d573e)

## [0.2.1] - 2025-12-02

### Changes

- fix: catch the expired creds exception and throw it using the method in utils (#388) (9826b08)
- re:Invent 2025 Feature Launch: AgentCore Policy Engine, Evals and Identity Custom Claims (#387) (70e3078)
- fix: Fail early if deployment package size exceeds 250MB (#386) (916f81d)
- fix: agent_config.name bug when running configure after create with production template mode (#384) (824316c)
- docs: update middleware integration in Runtime Overview (#381) (48968f4)
- fix: add missing basic template README. Also fix erroneous print statment in IAC path (#377) (63970da)
- feat: CLI UX improvements (#380) (da80cf5)
- chore: bump version to 0.2.0 (#376) (31a37ff)

## [0.2.0] - 2025-11-27

### Changes

- nit: spellcheck changes (#375) (ab82659)
- fix: remove unused imports; fix documentation pages (#374) (b6628a7)
- feat: change 'launch' command to 'deploy' command with backwards compatibility (#370) (4d66714)
- Update readme copy (#373) (7e7f089)
- Auto-enable CloudWatch observability  (#372) (f46e8e8)
- feat: implement agentcore create command. Related updates are made to… (#364) (ec1ce0f)
- docs: update async processing documentation to use manual task management (#371) (e47a5a0)
- feat: add multi-platform ARM64 support for dependency packaging (9932a85)
- update transaction search enablement instructions (#367) (b802d79)
- chore(doc): add memory and gateway to cli documentation (#363) (06c3282)
- feat: Add comprehensive observability CLI for agent telemetry (#360) (86c2390)
- chore: bump version to 0.1.34 (#355) (76dda3a)

## [0.1.34] - 2025-11-19

### Changes

- docs: add identity CLI quickstart and fix claude SDK path (#353) (1415eb3)
- feat: Add Memory/Gateway CLI support (#338) (70c4dee)
- feat: add Identity CLI commands for managing OAuth authentication and external service access (#332) (1dcc546)
- Add AWS Marketplace subscription permissions to execution role (#349) (0707685)
- chore: bump version to 0.1.33 (#347) (bc978cc)

## [0.1.33] - 2025-11-15

### Changes

- Update aws-opentelemetry-distro version in Dockerfile (#346) (d878ff8)
- chore: bump version to 0.1.32 (#335) (65e7ff2)

## [0.1.32] - 2025-11-06

### Changes

- Minor bug fix: Plumb --region command through into ConfigurationManager (#333) (8c2aee5)
- fix: Remove ExpectedBucketOwner parameter from create_bucket method (0c57292)
- ci: add Python version matrix testing to PRs (#329) (9714c81)
- chore: bump version to 0.1.31 (#328) (120639b)

## [0.1.31] - 2025-11-04

### Changes

- fix: Use itertools.cycle for time.time() mock to fix Python 3.12 compatibility (#327) (b180c33)
- chore: bump version to 0.1.30 (#326) (00778cd)
- feat: Add user-agent header 'agentcore-st/{version}' to runtime invocations (#325) (cdd5189)
- chore: bump version to 0.1.29 (#324) (faf2108)
- Update Direct Code Deploy message to clarify Python-only support (#323) (44b9b7a)
- fix: Multiple UI/UX improvements (#321) (47e25b2)
- docs: Remove duplicate --non-interactive option in CLI reference (#319) (f0a33a9)
- feat: Add code_zip deployment to the starter toolkit (#317) (3de907a)
- Update the Identity user guide with the latest OAuth2 3LO callback guidance (#292) (b989aab)
- chore: bump version to 0.1.28 (#315) (d4b6b37)

## [0.1.30] - 2025-11-04

### Changes

- feat: Add user-agent header 'agentcore-st/{version}' to runtime invocations (#325) (cdd5189)
- chore: bump version to 0.1.29 (#324) (faf2108)
- Update Direct Code Deploy message to clarify Python-only support (#323) (44b9b7a)
- fix: Multiple UI/UX improvements (#321) (47e25b2)
- docs: Remove duplicate --non-interactive option in CLI reference (#319) (f0a33a9)
- feat: Add code_zip deployment to the starter toolkit (#317) (3de907a)
- Update the Identity user guide with the latest OAuth2 3LO callback guidance (#292) (b989aab)
- chore: bump version to 0.1.28 (#315) (d4b6b37)

## [0.1.29] - 2025-11-04

### Changes

- Update Direct Code Deploy message to clarify Python-only support (#323) (44b9b7a)
- fix: Multiple UI/UX improvements (#321) (47e25b2)
- docs: Remove duplicate --non-interactive option in CLI reference (#319) (f0a33a9)
- feat: Add code_zip deployment to the starter toolkit (#317) (3de907a)
- Update the Identity user guide with the latest OAuth2 3LO callback guidance (#292) (b989aab)
- chore: bump version to 0.1.28 (#315) (d4b6b37)

## [0.1.28] - 2025-10-31

### Changes

- fix: prevent incorrect entrypoint inference when multiple candidates exist (#313) (c011ebf)
- docs: update quickstart example for agentcore-strands CI integration (#311) (ba056fb)
- fix: correct workflow output reference for external PR tests (#307) (a6d0bc1)
- chore: bump version to 0.1.27 (#309) (a501bcf)

## [0.1.27] - 2025-10-29

### Changes

- feat: Add destroy() method to Runtime notebook interface with comprehensive tests (#305) (c158d9c)
- Chore/workflow improvements (#301) (196500a)
- feat: Add VPC networking support for AgentCore Runtime (#294) (787f2c6)
- docs: update quickstart links to AWS documentation. test: fix memory test and improve commands coverage (#303) (d07fa8d)
- feat: add skip memory option in interactive configure flow (#298) (f9455bf)
- feat: Add runtime session lifecycle management with stop-session command (#287) (fb82e37)
- feat: adding strongly typed Self Managed strategy model (#300) (4806fe2)
- added ref to install jq (#296) (9855cb7)
- docs: update latest docs/samples from sampes repo (#297) (f61191a)
- docs: Add a2a and vpc documentation on agentcore (#288) (d76fcc1)
- chore: bump version to 0.1.26 (#291) (9dcf58e)

## [0.1.26] - 2025-10-17

### Changes

- Add direct dependency on Starlette as it is used in the OAuth2 callback local server (#290) (288e443)
- Implement 3LO Server on localhost:8081 to handle generating OAuth2 tokens (#282) (f2d33a5)
- fix(deps): restrict pydantic to versions below 2.41.3 (#280) (ec7880e)
- docs: enhance quickstart guides with improved structure and troubleshooting (#279) (19203e9)
- chore: bump version to 0.1.25 (#278) (57f1d40)

## [0.1.25] - 2025-10-13

### Changes

- docs: remove preview verbiage following Bedrock AgentCore GA release (#277) (232f172)
- chore: Add InvokeAgentRuntimeForUser permissions (#275) (9c8a50e)
- chore: bump version to 0.1.24 (#276) (316fc02)

## [0.1.24] - 2025-10-13

### Changes

- chore: remove workload access permissions from runtime execution policy (#274) (0f5ca36)
- docs: Add non-admin user permissions to quickstart (#271) (4599529)
- chore: bump version to 0.1.23 (#272) (598b292)

## [0.1.23] - 2025-10-11

### Changes

- feat: Improve multi-agent entrypoint handling (#270) (bf24fca)
- improve memory lifecycle management  (#253) (500d4f4)
- Update agentcore-quickstart-example.md (#269) (4b659b8)
- docs: streamline quickstart guide language and formatting (#268) (a269d39)
- docs: improve quickstart prerequisites and region handling (#266) (c1644df)
- chore: bump version to 0.1.22 (#263) (77bf849)

## [0.1.22] - 2025-10-09

### Changes

- Enhanced configuration management with source_path support and improved build workflow (#262) (949abae)
- feat: add request_header support for runtime config (#260) (e811f4f)
- fix: add non-interactive flag to integration tests (#261) (c99b5ee)
- Support vpc (#221) (8a9c3b4)
- chore: bump version to 0.1.21 (#259) (3e787bd)

## [0.1.21] - 2025-10-08

### Changes

- add a2a protocol notebook support (#258) (e656d63)
- Release v0.1.20 (#257) (1de8828)

## [0.1.20] - 2025-10-08

### Changes

- feat: Add A2A protocol support to AgentCore Runtime toolkit (#255) (84c9456)
- Fix documentation examples display (#254) (c699e4c)
- docs: improvements to quickstart (#247) (3ee881b)

## [0.1.19] - 2025-10-03

### Changes

- updates gateway created lambda to python 3.13 (#196) (c5e5642)
- Add explicit user creation config for Cognito pools (#218) (432898e)
- Labs (#245) (579d086)
- chore: bump version to 0.1.18 (#246) (c8d6c29)

## [0.1.18] - 2025-10-02

### Changes

- fix: add non_interactive parameter for notebooks and fix code style issues (#244) (03953bb)
- chore: bump version to 0.1.17 (#243) (99945c7)

## [0.1.17] - 2025-10-01

### Changes

- chore: sync main with PyPI version 0.1.16 (#242) (c414fe5)
- fix: initialize ConfigurationManager with non_interactive flag (#240) (3b92653)
- Add cleanup section and fix documentation links (#239) (cba1169)

## [0.1.16] - 2025-10-01

### Changes

- Update memory quickstart by @mikewrighton in #234
- chore: make doc titles more meaningful by @theumbrella1 in #229
- fix: don't fail validation for empty namespaces by @jona62 in #235

## [0.1.15] - 2025-10-01

### Changes

- Fixed test stability issues (#232) (ad5625d)
- chore: Add README for MemoryManager (#231) (b9fa36d)
- feat: Add automatic memory provisioning to Bedrock AgentCore CLI (#204) (d58b61c)
- Add required permission to retrieve OAuth2 Credential Provider client secret (#228) (6721d12)
- feat: Add validation to check to get_or_create_memory to provide a truly idempotent experience (#227) (29bab2e)
- fix: allow optional strategies on create memory (#225) (db5f2e0)
- Update Identity quickstart guide with a few corrections (#222) (6ea350f)
- feature: typed strategies and encryption_key_arn support on create_memory (#219) (7c726ce)
- Update quickstart with working example (#217) (1246704)
- feat: Add boto3.session to MemoryManager constructor (#211) (a838187)
- fix: Install mkdocs-llmstxt in deploy-docs act (#215) (80581c2)
- Release v0.1.14 (#214) (2d98f61)

## [0.1.14] - 2025-09-25

### Changes

- Fix: Runtime configure function now sets CodeBuild execution role from --code_build_execution_role parameter (#184) (7d7dffd)
- docs: Generate llm.txt via mkdocs-llmstxt (#213) (6459979)
- fix: llm.txt typo (#210) (f48ae5e)
- docs: Add llm.txt and file on runtime deployment (#202) (90dac4b)
- fix: correct pyproject.toml installation in subdirectories (#207) (ea01c65)

## [0.1.13] - 2025-09-24

### Changes

- Fix linter errors and ran formatter (#203) (64656b6)
- fix: add S3 bucket ownership verification (#194) (225dd86)
- quick start doc updates (#199) (3e9b930)
- Add ability to invoke runtime with custom headers (#200) (ba337db)
- revert dockerfile optimization (#198) (3285377)
- Added request header allowlist configuration support (#197) (7a7c65f)
- feat: change create_or_get_memory to get_or_create_memory to do the lookup before the create (#195) (ef22d20)
- Remove TestPyPI publishing step from release workflow (#186) (887e23b)
- feat: Initial commit for Memory manager (#169) (e067386)

## [0.1.12] - 2025-09-18

### Changes

- docs: address feedback and improve Runtime/Gateway documentation (#163) (a422708)
- chore: bump version to 0.1.11 (#180) (4e94d63)

## [0.1.11] - 2025-09-18


### Dependencies
- Updated to bedrock-agentcore SDK v0.1.4

## [0.1.10] - 2025-09-08

### Changes

- chore/improve invoke (#153) (824b22c)
- feat: add agentcore destroy command (#100) (0611649)
- chore: bump version to 0.1.9 (#152) (6e65256)

## [0.1.9] - 2025-09-07

### Changes

- fix: resolve regex escape sequence warnings (#151) (70d7381)
- feat(gateway): handle existing policies gracefully in _attach_policy (#140) (f372b99)
- chore: bump version to 0.1.8 (#150) (1421e48)

### Dependencies
- Updated to bedrock-agentcore SDK v0.1.3

## [0.1.8] - 2025-09-02

### Changes

- chore/cb latency optimization (#146) (3523bfa)
- chore(deps): update mkdocstrings-python requirement (#133) (8b8afb5)
- Release vv0.1.7 (b473e38)

## [0.1.7] - 2025-08-28

- Enhanced execution role permissions - Added relevant permissions for Runtime, Memory and Identity services to auto-created execution role (#132)
- Windows compatibility fix - Resolved file handle issue on Windows systems by properly closing NameTemporaryFile, fixing deployment failures with "process cannot access the file" errors (#106)
- Corrected managed policy name from AmazonBedrockAgentCoreFullAccess to BedrockAgentCoreFullAccess (#124)
- S3 permissions - Added missing S3 permissions documentation for bucket creation and lifecycle configuration (#124)
- Fixed IaC reference - Corrected typo in Infrastructure as Code reference (#124)
- Other documentation enhancements for clarity and completeness

## [0.1.6] - 2025-08-11

Updated SDK dependency to >=0.1.2 for improved thread pool handling and concurrency fixes

### Dependencies
- Updated to bedrock-agentcore SDK v0.1.2

## [0.1.5] - 2025-08-08

### Changes

- ci(deps): bump trufflesecurity/trufflehog from 3.82.3 to 3.90.3 (#99) (c055722)
- ci(deps): bump astral-sh/setup-uv from 3 to 6 (#80) (8f70a8c)
- increase botocore timeout (#108) (db90f00)
- bump the default otel dependency (#107) (4fd8429)
- bump version to 0.1.4 (#105) (a21ecfb)

## [0.1.4] - 2025-08-06

Added a utility to import from Bedrock Agents -> Bedrock AgentCore. Developers can generate and deploy a Langchain/Strands + AgentCore agent from a selected Bedrock Agent. The output agent leverages AgentCore primitives such as Gateway, Observability, Memory, and Code Interpreter. Added documentation on usage and design of this utility. This utility does not introduce any breaking changes. It is aimed towards Bedrock Agents customers who want to try a code-first, extensible approach with AgentCore.

## [0.1.3] - 2025-08-01

### BREAKING CHANGES
- **CodeBuild is now the default launch method** - The `--codebuild` flag is no longer needed
  - To use local Docker builds, you must now explicitly use `--local-build` flag
  - This change improves the default user experience by building ARM64 containers in the cloud without requiring local Docker

### Added
- **Streaming invoke support re-enabled** - Restored streaming functionality for real-time agent responses
- **Extended request timeout** - Increased invoke request timeout from default to 900 seconds (15 minutes) to support long-running agent operations

### Changed
- **Default launch behavior** - CodeBuild is now the default (`use_codebuild=True`)
  - Users no longer need Docker installed locally for standard deployments
  - Automatic ARM64 container builds in AWS CodeBuild
  - Use `agentcore launch` for cloud builds (default)
  - Use `agentcore launch --local-build` for local Docker builds

### Improved
- **Enhanced CLI help text** - Clearer descriptions guide users toward recommended options
- **Better error messages** - Actionable recommendations for common issues
- **Conflict handling** - Enhanced exception messages now suggest using `--auto-update-on-conflict` flag


## [0.1.2] - 2025-07-23

### Fixed
- **S3 bucket creation in us-east-1 region** - Fixed CodeBuild S3 bucket creation failure
  - Removed unsupported `LocationConstraint` parameter for us-east-1 region
  - us-east-1 is the default S3 region and does not accept LocationConstraint
  - CodeBuild feature now works correctly in all AWS regions including IAD

### Dependencies
- Updated to use bedrock-agentcore SDK v0.1.1

## [0.1.1] - 2025-07-22

### Added
- **Multi-platform Docker build support via AWS CodeBuild** (#1)
  - New `--codebuild` flag for `agentcore launch` command enables ARM64 container builds
  - Complete `CodeBuildService` class with ARM64-optimized build pipeline
  - Automated infrastructure provisioning (S3 buckets, IAM roles, CodeBuild projects)
  - ARM64-optimized buildspec with Docker BuildKit caching and parallel push operations
  - Smart source management with .dockerignore pattern support and S3 lifecycle policies
  - Real-time build monitoring with detailed phase tracking
  - Support for `aws/codebuild/amazonlinux2-aarch64-standard:3.0` image
  - ECR caching strategy for faster ARM64 builds

- **Automatic IAM execution role creation** (#2)
  - Auto-creation of IAM execution roles for Bedrock AgentCore Runtime
  - Policy templates for execution role and trust policy
  - Detailed logging and progress tracking during role creation
  - Informative error messages for common IAM scenarios
  - Eliminates need for manual IAM role creation before deployment

- **Auto-update on conflict for agent deployments** (#3)
  - New `--auto-update-on-conflict` flag for `agentcore launch` command
  - Automatically updates existing agents instead of failing with conflict errors
  - Available in both CLI and notebook interfaces
  - Streamlines iterative development and deployment workflows

### Changed
- Enhanced `agentcore launch` command to support both local Docker and CodeBuild workflows
- Improved error handling patterns throughout the codebase
- Updated AWS SDK exception handling to use standard `ClientError` patterns instead of service-specific exceptions

### Fixed
- Fixed AWS IAM exception handling by replacing problematic service-specific exceptions with standard `ClientError` patterns
- Resolved pre-commit hook compliance issues with proper code formatting

### Improved
- Added 90%+ test coverage with 20+ new comprehensive test cases
- Enhanced error handling with proper AWS SDK patterns
- Improved build reliability and monitoring capabilities
- Better user experience with one-command ARM64 deployment

## [0.1.0] - 2025-07-16

### Added
- Initial release of Bedrock AgentCore Starter Toolkit
- CLI toolkit for deploying AI agents to Amazon Bedrock AgentCore
- Zero infrastructure management with built-in gateway and memory integrations
- Support for popular frameworks (Strands, LangGraph, CrewAI, custom agents)
- Core CLI commands: `configure`, `launch`, `invoke`, `status`
- Local testing capabilities with `--local` flag
- Integration with Bedrock AgentCore SDK
- Basic Docker containerization support
- Comprehensive documentation and examples
