# AgentSkillUpdate

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** |  | [optional] 
**files** | **dict(str, str)** |  | [optional] 
**pinned** | **bool** | Pinned is admin-only like Status: true pins the skill to the top of every user&#39;s prompt index, exempt from the row cap; false unpins. nil leaves it unchanged. A non-nil Pinned from a non-admin is ErrInvalidSkill. | [optional] 
**rollback_to** | **int** | RollbackTo (#2265) is the admin-only rollback: re-point the served version at an EARLIER retained version of the skill (see SkillDetail.Versions). Manifest-only — files and, when the target&#39;s SKILL.md frontmatter declares one, description refresh from that version; any pending draft is dropped; no file rows are written. It must be sent alone. ErrInvalidSkill when combined with any other field, from a non-admin, for the served version itself or anything newer (drafts are published by approve, never by rollback), for a version with no complete rows, or on a skill never approved (nothing served to roll back from). 0 means \&quot;not a rollback\&quot;. Its own JSON key so a client round-tripping the GET body (which carries &#x60;version&#x60;) into PUT never triggers it by accident. | [optional] 
**status** | **str** |  | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


