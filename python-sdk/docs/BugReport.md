# BugReport


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**reporter_user_id** | **str** |  | [optional] 
**area** | **str** |  | [optional] 
**severity** | **str** |  | [optional] 
**title** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**steps_to_repro** | **str** |  | [optional] 
**expected** | **str** |  | [optional] 
**actual** | **str** |  | [optional] 
**context** | **str** |  | [optional] 
**attachments** | **str** |  | [optional] 
**status** | **str** |  | [optional] 
**assignee** | **str** |  | [optional] 
**resolution_note** | **str** |  | [optional] 
**fix_link** | **str** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**updated_at** | **datetime** |  | [optional] 

## Example

```python
from webrobot.models.bug_report import BugReport

# TODO update the JSON string below
json = "{}"
# create an instance of BugReport from a JSON string
bug_report_instance = BugReport.from_json(json)
# print the JSON string representation of the object
print(BugReport.to_json())

# convert the object into a dict
bug_report_dict = bug_report_instance.to_dict()
# create an instance of BugReport from a dict
bug_report_from_dict = BugReport.from_dict(bug_report_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


