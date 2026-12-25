# StartPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**profile_id** | **int** |  | [optional] 
**profile_name** | **str** |  | [optional] 
**app_user_email** | **str** |  | [optional] 
**profile_url** | **str** |  | [optional] 
**inputs** | **Dict[str, str]** |  | [optional] 
**force_reauthor** | **bool** |  | [optional] 
**max_budget_usd** | **float** |  | [optional] 
**budget_ceiling** | **bool** |  | [optional] 
**max_turns** | **int** |  | [optional] 
**llm_provider** | **str** |  | [optional] 
**namespace** | **str** |  | [optional] 
**cluster_selector** | **str** |  | [optional] 
**image** | **str** |  | [optional] 
**working_dir** | **str** |  | [optional] 
**entrypoint** | **str** |  | [optional] 
**runtime_env_yaml** | **str** |  | [optional] 
**ttl_seconds** | **int** |  | [optional] 
**active_deadline_seconds** | **int** |  | [optional] 
**env_passthrough** | **Dict[str, str]** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**project_id** | **str** |  | [optional] 
**user_id** | **str** |  | [optional] 
**hpc_credential_id** | **int** |  | [optional] 
**hpc_time** | **str** |  | [optional] 
**hpc_partition** | **str** |  | [optional] 
**hpc_account** | **str** |  | [optional] 
**hpc_workers** | **int** |  | [optional] 
**hpc_worker_cpus** | **int** |  | [optional] 
**hpc_nodes** | **int** |  | [optional] 
**hpc_llm_model** | **str** |  | [optional] 
**hpc_llm_gpus** | **int** |  | [optional] 
**hpc_llm_max_model_len** | **int** |  | [optional] 
**hpc_llm_tool_parser** | **str** |  | [optional] 
**runpod_credential_id** | **int** |  | [optional] 
**runpod_gpu_type** | **str** |  | [optional] 
**runpod_gpu_count** | **int** |  | [optional] 
**runpod_cpu_flavor** | **str** |  | [optional] 
**runpod_vcpu** | **int** |  | [optional] 
**runpod_hours** | **float** |  | [optional] 
**runpod_data_center** | **str** |  | [optional] 
**runpod_cloud** | **str** |  | [optional] 
**runpod_disk_gb** | **int** |  | [optional] 
**runpod_llm_model** | **str** |  | [optional] 
**runpod_llm_model_id** | **str** |  | [optional] 
**runpod_llm_max_model_len** | **int** |  | [optional] 
**runpod_llm_tool_parser** | **str** |  | [optional] 
**runpod_llm_api** | **str** |  | [optional] 
**runpod_llm_reasoning_parser** | **str** |  | [optional] 
**runpod_vllm_version** | **str** |  | [optional] 
**partitioning** | **Dict[str, object]** |  | [optional] 
**use_ephemeral_vms** | **bool** |  | [optional] 
**vm_count** | **int** |  | [optional] 
**vm_size** | **str** |  | [optional] 
**vm_roles** | **List[str]** |  | [optional] 
**cloud_credentials** | **Dict[str, str]** |  | [optional] 
**hetzner_credential_id** | **int** |  | [optional] 
**engine** | **str** |  | [optional] 
**use_ephemeral_elastic_browser_vms** | **bool** |  | [optional] 
**elastic_browser_vm_count** | **int** |  | [optional] 
**camoufox_mode** | **str** |  | [optional] 
**elastic_browser_cloud_credential_id** | **int** |  | [optional] 
**elastic_browser_vm_lifecycle** | **str** |  | [optional] 

## Example

```python
from webrobot.models.start_payload import StartPayload

# TODO update the JSON string below
json = "{}"
# create an instance of StartPayload from a JSON string
start_payload_instance = StartPayload.from_json(json)
# print the JSON string representation of the object
print(StartPayload.to_json())

# convert the object into a dict
start_payload_dict = start_payload_instance.to_dict()
# create an instance of StartPayload from a dict
start_payload_from_dict = StartPayload.from_dict(start_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


