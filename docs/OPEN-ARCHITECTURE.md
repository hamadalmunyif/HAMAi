# HAMAi Open Architecture
## Decision
Local-first execution; optional federated compute; no mandatory paid service.
## Dependency strategy
Prefer upstream packages pinned to reviewed versions. Use adapters to isolate APIs. Fork only when a necessary change cannot be made upstream; retain attribution and license, track upstream commit, and submit improvements upstream when feasible.
## Publication gate
Before making the repository public, inspect all branches, tags and history for credentials, private audio, voice models, personal data and third-party restricted assets. Rotate exposed credentials. Select an explicit license for original code after reviewing ownership and dependencies. Do not publish restricted model weights.
## Runtime strategy
Local CPU/GPU first; browser when compatible; self-hosted workers; optional free hosted compute within provider terms and confirmed quotas. Never upload private recordings without authorization.
## Acceptance
Require actual runtime tests, versioned dependencies, model checksum and license evidence. For oud replacement require isolated target, residual audition, timing and replacement verification. Do not treat generic stems as isolated oud.
## First integrations
AudioSep (target separation), Demucs (group separation), Basic Pitch (transcription), FluidSynth (rendering). All remain candidates until tested. SAM Audio requires separate access and license review.
