# moralis_evm.DeFiApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_pair_address**](DeFiApi.md#get_pair_address) | **GET** /{token0_address}/{token1_address}/pairAddress | Get DEX token pair address
[**get_pair_price**](DeFiApi.md#get_pair_price) | **GET** /{token0_address}/{token1_address}/price | Get DEX token pair price
[**get_pair_reserves**](DeFiApi.md#get_pair_reserves) | **GET** /{pair_address}/reserves | Get DEX token pair reserves


# **get_pair_address**
> ReservesCollection get_pair_address(exchange, token0_address, token1_address, chain=chain, to_block=to_block, to_date=to_date)

Get DEX token pair address

Fetch the pair data of the provided token0+token1 combination. The token0 and token1 options are interchangable (ie. there is no different outcome in \"token0=WETH and token1=USDT\" or \"token0=USDT and token1=WETH\") 

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.reserves_collection import ReservesCollection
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
    api_instance = moralis_evm.DeFiApi(api_client)
    exchange = 'uniswapv2' # str | The factory name or address of the token exchange
    token0_address = '0x2b591e99afe9f32eaa6214f7b7629768c40eeb39' # str | The token0 address
    token1_address = '0xdac17f958d2ee523a2206206994597c13d831ec7' # str | The token1 address
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    to_block = 'to_block_example' # str | The block number to get the reserves from (optional)
    to_date = 'to_date_example' # str | Get the reserves up to this date (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)

    try:
        # Get DEX token pair address
        api_response = api_instance.get_pair_address(exchange, token0_address, token1_address, chain=chain, to_block=to_block, to_date=to_date)
        print("The response of DeFiApi->get_pair_address:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DeFiApi->get_pair_address: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **exchange** | **str**| The factory name or address of the token exchange | 
 **token0_address** | **str**| The token0 address | 
 **token1_address** | **str**| The token1 address | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **to_block** | **str**| The block number to get the reserves from | [optional] 
 **to_date** | **str**| Get the reserves up to this date (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 

### Return type

[**ReservesCollection**](ReservesCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the pair address of the two tokens. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_pair_price**
> GetPairPrice200Response get_pair_price(token0_address, token1_address, chain=chain, to_block=to_block, to_date=to_date, exchange=exchange)

Get DEX token pair price

Get the price of a given token pair. Only Uniswap V2 based exchanges supported at the moment.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.get_pair_price200_response import GetPairPrice200Response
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
    api_instance = moralis_evm.DeFiApi(api_client)
    token0_address = '0xae7ab96520de3a18e5e111b5eaab095312d7fe84' # str | The token0 address
    token1_address = '0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2' # str | The token1 address
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    to_block = 'to_block_example' # str | The block number to get the reserves from (optional)
    to_date = 'to_date_example' # str | Get the price up to this date (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    exchange = 'exchange_example' # str | The factory name or address of the token exchange (optional)

    try:
        # Get DEX token pair price
        api_response = api_instance.get_pair_price(token0_address, token1_address, chain=chain, to_block=to_block, to_date=to_date, exchange=exchange)
        print("The response of DeFiApi->get_pair_price:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DeFiApi->get_pair_price: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **token0_address** | **str**| The token0 address | 
 **token1_address** | **str**| The token1 address | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **to_block** | **str**| The block number to get the reserves from | [optional] 
 **to_date** | **str**| Get the price up to this date (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **exchange** | **str**| The factory name or address of the token exchange | [optional] 

### Return type

[**GetPairPrice200Response**](GetPairPrice200Response.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the pair price |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_pair_reserves**
> GetPairReserves200Response get_pair_reserves(pair_address, chain=chain, to_block=to_block, to_date=to_date)

Get DEX token pair reserves

Get the liquidity reserves for a given pair address. Only Uniswap V2 based exchanges supported at the moment.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.get_pair_reserves200_response import GetPairReserves200Response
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
    api_instance = moralis_evm.DeFiApi(api_client)
    pair_address = '0xa2107fa5b38d9bbd2c461d6edf11b11a50f6b974' # str | The liquidity pair address
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    to_block = 'to_block_example' # str | The block number to get the reserves from (optional)
    to_date = 'to_date_example' # str | Get the reserves up to this date (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)

    try:
        # Get DEX token pair reserves
        api_response = api_instance.get_pair_reserves(pair_address, chain=chain, to_block=to_block, to_date=to_date)
        print("The response of DeFiApi->get_pair_reserves:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DeFiApi->get_pair_reserves: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **pair_address** | **str**| The liquidity pair address | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **to_block** | **str**| The block number to get the reserves from | [optional] 
 **to_date** | **str**| Get the reserves up to this date (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 

### Return type

[**GetPairReserves200Response**](GetPairReserves200Response.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the pair reserves |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

