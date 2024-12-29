# Ohlcv


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**timestamp** | **str** |  | [optional] 
**open** | **float** |  | [optional] 
**high** | **float** |  | [optional] 
**low** | **float** |  | [optional] 
**close** | **float** |  | [optional] 
**volume** | **float** |  | [optional] 
**trades** | **float** |  | [optional] 

## Example

```python
from moralis_evm.models.ohlcv import Ohlcv

# TODO update the JSON string below
json = "{}"
# create an instance of Ohlcv from a JSON string
ohlcv_instance = Ohlcv.from_json(json)
# print the JSON string representation of the object
print(Ohlcv.to_json())

# convert the object into a dict
ohlcv_dict = ohlcv_instance.to_dict()
# create an instance of Ohlcv from a dict
ohlcv_from_dict = Ohlcv.from_dict(ohlcv_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


