# TimeFrames


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_1h** | **float** | The 1 hour change of the token | 
**var_1d** | **float** | The 1 day change of the token | 
**var_1w** | **float** | The 1 week change of the token | 
**var_1_m** | **float** | The 1 month change of the token | 

## Example

```python
from moralis_evm.models.time_frames import TimeFrames

# TODO update the JSON string below
json = "{}"
# create an instance of TimeFrames from a JSON string
time_frames_instance = TimeFrames.from_json(json)
# print the JSON string representation of the object
print(TimeFrames.to_json())

# convert the object into a dict
time_frames_dict = time_frames_instance.to_dict()
# create an instance of TimeFrames from a dict
time_frames_from_dict = TimeFrames.from_dict(time_frames_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


