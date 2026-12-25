# TenantRagQueryRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**question** | **str** |  | [optional] 
**index_name** | **str** |  | [optional] 
**retriever_id** | **str** |  | [optional] 
**pipeline_id** | **str** |  | [optional] 
**project_name** | **str** |  | [optional] 
**top_k** | **int** |  | [optional] 
**filters** | **Dict[str, object]** |  | [optional] 

## Example

```python
from webrobot.models.tenant_rag_query_request import TenantRagQueryRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantRagQueryRequest from a JSON string
tenant_rag_query_request_instance = TenantRagQueryRequest.from_json(json)
# print the JSON string representation of the object
print(TenantRagQueryRequest.to_json())

# convert the object into a dict
tenant_rag_query_request_dict = tenant_rag_query_request_instance.to_dict()
# create an instance of TenantRagQueryRequest from a dict
tenant_rag_query_request_from_dict = TenantRagQueryRequest.from_dict(tenant_rag_query_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


