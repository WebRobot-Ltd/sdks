# AgenticMcpServer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**type** | **str** |  | [optional] 
**url** | **str** |  | [optional] 
**command** | **str** |  | [optional] 
**args_json** | **str** |  | [optional] 
**headers_json** | **str** |  | [optional] 
**allow** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 
**credential_id** | **int** |  | [optional] 
**auth_header** | **str** |  | [optional] 
**auth_scheme** | **str** |  | [optional] 
**profile_ids** | **List[int]** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**updated_at** | **datetime** |  | [optional] 
**created_by_id** | **int** |  | [optional] 

## Example

```python
from webrobot.models.agentic_mcp_server import AgenticMcpServer

# TODO update the JSON string below
json = "{}"
# create an instance of AgenticMcpServer from a JSON string
agentic_mcp_server_instance = AgenticMcpServer.from_json(json)
# print the JSON string representation of the object
print(AgenticMcpServer.to_json())

# convert the object into a dict
agentic_mcp_server_dict = agentic_mcp_server_instance.to_dict()
# create an instance of AgenticMcpServer from a dict
agentic_mcp_server_from_dict = AgenticMcpServer.from_dict(agentic_mcp_server_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


