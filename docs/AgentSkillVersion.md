# AgentSkillVersion

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_at** | **str** |  | [optional] 
**draft** | **bool** |  | [optional] 
**files** | **list[str]** |  | [optional] 
**semver** | **str** | Semver is the version this revision&#39;s SKILL.md declares in its frontmatter (VersionFromFrontmatter), e.g. \&quot;2.0.0\&quot; for a vendored bundle; empty when the file has none. Informational: two revisions may declare the same semver, so rollback names the revision. | [optional] 
**source** | [**AgentSkillVersionSource**](AgentSkillVersionSource.md) |  | [optional] 
**version** | **int** |  | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


