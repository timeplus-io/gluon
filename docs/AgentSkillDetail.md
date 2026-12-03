# AgentSkillDetail

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_at** | **str** |  | [optional] 
**created_by** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**draft_by** | **str** | DraftBy is who authored the pending draft (empty when DraftVersion is 0, cleared on approve). Distinct from CreatedBy, which never changes once a skill exists: a workspace skill&#39;s original creator and the person who later stages a draft edit on it are not necessarily the same user, and CreatedBy must stay stable as creator attribution regardless of who is currently drafting a revision. | [optional] 
**draft_file_contents** | **dict(str, str)** |  | [optional] 
**draft_version** | **int** |  | [optional] 
**file_contents** | **dict(str, str)** |  | [optional] 
**files** | **list[str]** |  | [optional] 
**id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**pinned** | **bool** | Pinned rows sort first in the prompt&#39;s skills index, are exempt from its row cap (still subject to the byte ceiling) — the same idea as memory&#39;s kind&#x3D;pinned — and have their SKILL.md content injected into the system prompt outright (#2303, prompts.BuildSkillsSection, budgeted by PinnedContentMaxBytes). Seeded rows are pinned on creation; admins pin/unpin via the management API. | [optional] 
**scope** | **str** |  | [optional] 
**seed_hash** | **str** | SeedHash is set on rows seeded from the vendored bundles compiled into the binary: the hash of the bundle last written by Store.Seed. Non-empty marks a vendored-origin skill; Seed compares it to the current binary&#39;s bundle hash to decide whether to overwrite. Human edits advance Version but never touch SeedHash, so a changed binary always overwrites (the user&#39;s chosen upgrade rule) while an unchanged one is a no-op. | [optional] 
**semver** | **str** | Semver is what the served version&#39;s SKILL.md declares (see skill.VersionInfo.Semver); empty when it declares none. | [optional] 
**source** | [**AgentSkillSource**](AgentSkillSource.md) |  | [optional] 
**status** | **str** |  | [optional] 
**updated_at** | **str** |  | [optional] 
**version** | **int** |  | [optional] 
**versions** | [**list[AgentSkillVersion]**](AgentSkillVersion.md) | Versions is admin-only (nil for everyone else): it is the rollback picker&#39;s input, and it names every draft&#39;s paths and declared semver, which the draft-content gate withholds from non-drafters. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


