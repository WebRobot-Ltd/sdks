# QueryPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**question** | **str** |  | [optional] 
**filters** | **Dict[str, str]** |  | [optional] 
**index_name** | **str** |  | [optional] 
**project_name** | **str** |  | [optional] 
**top_k** | **int** |  | [optional] 
**retriever_id** | **str** |  | [optional] 
**pipeline_id** | **str** |  | [optional] 

## Example

```python
from webrobot.models.query_payload import QueryPayload

# TODO update the JSON string below
json = "{}"
# create an instance of QueryPayload from a JSON string
query_payload_instance = QueryPayload.from_json(json)
# print the JSON string representation of the object
print(QueryPayload.to_json())

# convert the object into a dict
query_payload_dict = query_payload_instance.to_dict()
# create an instance of QueryPayload from a dict
query_payload_from_dict = QueryPayload.from_dict(query_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


