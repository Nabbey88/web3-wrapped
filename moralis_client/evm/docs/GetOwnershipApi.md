# moralis_evm.GetOwnershipApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_token_owners**](GetOwnershipApi.md#get_token_owners) | **GET** /erc20/{token_address}/owners | Get ERC20 token owners by contract


# **get_token_owners**
> Erc20TokenOwnerCollection get_token_owners(token_address, chain=chain, limit=limit, cursor=cursor, order=order)

Get ERC20 token owners by contract

Identify the major holders of an ERC20 token and understand their ownership percentages

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.erc20_token_owner_collection import Erc20TokenOwnerCollection
from moralis_evm.models.order_list import OrderList
from moralis_evm.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://deep-index.moralis.io/api/v2.2
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_evm.Configuration(
    host = "https://deep-index.moralis.io/api/v2.2"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with moralis_evm.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_evm.GetOwnershipApi(api_client)
    token_address = '0x7d1afa7b718fb893db30a3abc0cfc608aacfebb0' # str | The address of the token contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    limit = 56 # int | The desired page size of the result. (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)

    try:
        # Get ERC20 token owners by contract
        api_response = api_instance.get_token_owners(token_address, chain=chain, limit=limit, cursor=cursor, order=order)
        print("The response of GetOwnershipApi->get_token_owners:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetOwnershipApi->get_token_owners: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **token_address** | **str**| The address of the token contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **limit** | **int**| The desired page size of the result. | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]

### Return type

[**Erc20TokenOwnerCollection**](Erc20TokenOwnerCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of owners of an ERC20 token |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

