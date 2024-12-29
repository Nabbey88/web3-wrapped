# moralis_evm.GetFloorPriceApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_nft_floor_price_by_contract**](GetFloorPriceApi.md#get_nft_floor_price_by_contract) | **GET** /nft/{address}/floor-price | Get NFT floor price by contract
[**get_nft_floor_price_by_token**](GetFloorPriceApi.md#get_nft_floor_price_by_token) | **GET** /nft/{address}/{token_id}/floor-price | Get NFT floor price by token
[**get_nft_historical_floor_price_by_contract**](GetFloorPriceApi.md#get_nft_historical_floor_price_by_contract) | **GET** /nft/{address}/floor-price/historical | Get historical NFT floor price by contract


# **get_nft_floor_price_by_contract**
> ContractFloorPrice get_nft_floor_price_by_contract(address, chain=chain)

Get NFT floor price by contract

Get floor price for a given contract.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.contract_floor_price import ContractFloorPrice
from moralis_evm.models.nft_floor_price_chain_list import NftFloorPriceChainList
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
    api_instance = moralis_evm.GetFloorPriceApi(api_client)
    address = '0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d' # str | The address of the NFT contract
    chain = eth # NftFloorPriceChainList | The chain to query (optional) (default to eth)

    try:
        # Get NFT floor price by contract
        api_response = api_instance.get_nft_floor_price_by_contract(address, chain=chain)
        print("The response of GetFloorPriceApi->get_nft_floor_price_by_contract:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetFloorPriceApi->get_nft_floor_price_by_contract: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**NftFloorPriceChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**ContractFloorPrice**](ContractFloorPrice.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the conract&#39;s floor price |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_floor_price_by_token**
> TokenFloorPrice get_nft_floor_price_by_token(address, token_id, chain=chain)

Get NFT floor price by token

Get floor price for a given token.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.nft_floor_price_chain_list import NftFloorPriceChainList
from moralis_evm.models.token_floor_price import TokenFloorPrice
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
    api_instance = moralis_evm.GetFloorPriceApi(api_client)
    address = '0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d' # str | The address of the NFT contract
    token_id = '2441' # str | The token ID of the NFT
    chain = eth # NftFloorPriceChainList | The chain to query (optional) (default to eth)

    try:
        # Get NFT floor price by token
        api_response = api_instance.get_nft_floor_price_by_token(address, token_id, chain=chain)
        print("The response of GetFloorPriceApi->get_nft_floor_price_by_token:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetFloorPriceApi->get_nft_floor_price_by_token: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **token_id** | **str**| The token ID of the NFT | 
 **chain** | [**NftFloorPriceChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**TokenFloorPrice**](TokenFloorPrice.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the token&#39;s floor price |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_historical_floor_price_by_contract**
> HistoricalContractFloorResponse get_nft_historical_floor_price_by_contract(interval, address, chain=chain, cursor=cursor)

Get historical NFT floor price by contract

Get historical floor price for a given contract.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.historical_contract_floor_response import HistoricalContractFloorResponse
from moralis_evm.models.nft_floor_price_chain_list import NftFloorPriceChainList
from moralis_evm.models.nft_floor_price_interval_list import NftFloorPriceIntervalList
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
    api_instance = moralis_evm.GetFloorPriceApi(api_client)
    interval = 1d # NftFloorPriceIntervalList | The duration to query (default to 1d)
    address = '0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d' # str | The address of the NFT contract
    chain = eth # NftFloorPriceChainList | The chain to query (optional) (default to eth)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)

    try:
        # Get historical NFT floor price by contract
        api_response = api_instance.get_nft_historical_floor_price_by_contract(interval, address, chain=chain, cursor=cursor)
        print("The response of GetFloorPriceApi->get_nft_historical_floor_price_by_contract:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetFloorPriceApi->get_nft_historical_floor_price_by_contract: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **interval** | [**NftFloorPriceIntervalList**](.md)| The duration to query | [default to 1d]
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**NftFloorPriceChainList**](.md)| The chain to query | [optional] [default to eth]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 

### Return type

[**HistoricalContractFloorResponse**](HistoricalContractFloorResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the conract&#39;s historical floor price |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

