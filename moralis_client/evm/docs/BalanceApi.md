# moralis_evm.BalanceApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_native_balance**](BalanceApi.md#get_native_balance) | **GET** /{address}/balance | Get native balance by wallet
[**get_native_balances_for_addresses**](BalanceApi.md#get_native_balances_for_addresses) | **GET** /wallets/balances | Get balance for a set of wallet


# **get_native_balance**
> NativeBalance get_native_balance(address, chain=chain, to_block=to_block)

Get native balance by wallet

Get the native balance for a specific wallet address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.native_balance import NativeBalance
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
    api_instance = moralis_evm.BalanceApi(api_client)
    address = '0x057Ec652A4F150f7FF94f089A38008f49a0DF88e' # str | The address from which the native balance will be checked
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    to_block = 3.4 # float | The block number up to which the balances will be checked. (optional)

    try:
        # Get native balance by wallet
        api_response = api_instance.get_native_balance(address, chain=chain, to_block=to_block)
        print("The response of BalanceApi->get_native_balance:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BalanceApi->get_native_balance: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address from which the native balance will be checked | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **to_block** | **float**| The block number up to which the balances will be checked. | [optional] 

### Return type

[**NativeBalance**](NativeBalance.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the native balance for a specific address |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_native_balances_for_addresses**
> List[NativeBalancesInner] get_native_balances_for_addresses(wallet_addresses, chain=chain, to_block=to_block)

Get balance for a set of wallet

Get the native balances for a set of specific addresses

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.native_balances_inner import NativeBalancesInner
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
    api_instance = moralis_evm.BalanceApi(api_client)
    wallet_addresses = ['wallet_addresses_example'] # List[str] | The addresses to get metadata for
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    to_block = 3.4 # float | The block number on which the balances should be checked (optional)

    try:
        # Get balance for a set of wallet
        api_response = api_instance.get_native_balances_for_addresses(wallet_addresses, chain=chain, to_block=to_block)
        print("The response of BalanceApi->get_native_balances_for_addresses:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BalanceApi->get_native_balances_for_addresses: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **wallet_addresses** | [**List[str]**](str.md)| The addresses to get metadata for | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **to_block** | **float**| The block number on which the balances should be checked | [optional] 

### Return type

[**List[NativeBalancesInner]**](NativeBalancesInner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of balances |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

