# moralis_solana.TokenApi

All URIs are relative to *https://solana-gateway.moralis.io*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_aggregated_token_pair_stats**](TokenApi.md#get_aggregated_token_pair_stats) | **GET** /token/{network}/{address}/pairs/stats | Get aggregated token pair statistics by address
[**get_candle_sticks**](TokenApi.md#get_candle_sticks) | **GET** /token/{network}/pairs/{address}/ohlcv | Get candlesticks for a pair address
[**get_pair_stats**](TokenApi.md#get_pair_stats) | **GET** /token/{network}/pairs/{pairAddress}/stats | Get pair stats
[**get_snipers_by_pair_address**](TokenApi.md#get_snipers_by_pair_address) | **GET** /token/{network}/pairs/{address}/snipers | Get snipers by pair address
[**get_swaps_by_pair_address**](TokenApi.md#get_swaps_by_pair_address) | **GET** /token/{network}/pairs/{pairAddress}/swaps | Get all swap related transactions (buy, sell, add liquidity &amp; remove liquidity) for a specific pair address.
[**get_swaps_by_token_address**](TokenApi.md#get_swaps_by_token_address) | **GET** /token/{network}/{tokenAddress}/swaps | Get all swap related transactions (buy, sell) for a specific token address.
[**get_token_metadata**](TokenApi.md#get_token_metadata) | **GET** /token/{network}/{address}/metadata | Get Token metadata
[**get_token_pairs**](TokenApi.md#get_token_pairs) | **GET** /token/{network}/{address}/pairs | Get token pairs by address
[**get_token_price**](TokenApi.md#get_token_price) | **GET** /token/{network}/{address}/price | Get token price


# **get_aggregated_token_pair_stats**
> SupportedPairStatsResponse get_aggregated_token_pair_stats(network, address)

Get aggregated token pair statistics by address

Get aggregated statistics across supported pairs of a token.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_solana
from moralis_solana.models.supported_pair_stats_response import SupportedPairStatsResponse
from moralis_solana.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://solana-gateway.moralis.io
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_solana.Configuration(
    host = "https://solana-gateway.moralis.io"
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
with moralis_solana.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_solana.TokenApi(api_client)
    network = mainnet # str | The network to query (default to mainnet)
    address = 'address_example' # str | The address of the contract

    try:
        # Get aggregated token pair statistics by address
        api_response = api_instance.get_aggregated_token_pair_stats(network, address)
        print("The response of TokenApi->get_aggregated_token_pair_stats:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_aggregated_token_pair_stats: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**| The network to query | [default to mainnet]
 **address** | **str**| The address of the contract | 

### Return type

[**SupportedPairStatsResponse**](SupportedPairStatsResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_candle_sticks**
> GetCandleSticksResponse get_candle_sticks(network, address, timeframe, currency, from_date, to_date, limit=limit, cursor=cursor)

Get candlesticks for a pair address

Gets the candlesticks for a specific pair address

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_solana
from moralis_solana.models.get_candle_sticks_response import GetCandleSticksResponse
from moralis_solana.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://solana-gateway.moralis.io
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_solana.Configuration(
    host = "https://solana-gateway.moralis.io"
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
with moralis_solana.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_solana.TokenApi(api_client)
    network = mainnet # str | The network to query (default to mainnet)
    address = 'address_example' # str | The address of the pair
    timeframe = 1min # str | The interval of the candle stick (default to 1min)
    currency = usd # str | The currency format (default to usd)
    from_date = '2024-10-09' # str | The starting date (format in seconds or datestring accepted by momentjs) (default to '2024-10-09')
    to_date = '2024-10-10' # str | The ending date (format in seconds or datestring accepted by momentjs) (default to '2024-10-10')
    limit = 100 # float | The limit of result per page (optional) (default to 100)
    cursor = 'cursor_example' # str | The cursor to the next page (optional)

    try:
        # Get candlesticks for a pair address
        api_response = api_instance.get_candle_sticks(network, address, timeframe, currency, from_date, to_date, limit=limit, cursor=cursor)
        print("The response of TokenApi->get_candle_sticks:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_candle_sticks: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**| The network to query | [default to mainnet]
 **address** | **str**| The address of the pair | 
 **timeframe** | **str**| The interval of the candle stick | [default to 1min]
 **currency** | **str**| The currency format | [default to usd]
 **from_date** | **str**| The starting date (format in seconds or datestring accepted by momentjs) | [default to &#39;2024-10-09&#39;]
 **to_date** | **str**| The ending date (format in seconds or datestring accepted by momentjs) | [default to &#39;2024-10-10&#39;]
 **limit** | **float**| The limit of result per page | [optional] [default to 100]
 **cursor** | **str**| The cursor to the next page | [optional] 

### Return type

[**GetCandleSticksResponse**](GetCandleSticksResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_pair_stats**
> GetPairStatsResponse get_pair_stats(network, pair_address)

Get pair stats

Get the pair stats for a given pair address and network.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_solana
from moralis_solana.models.get_pair_stats_response import GetPairStatsResponse
from moralis_solana.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://solana-gateway.moralis.io
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_solana.Configuration(
    host = "https://solana-gateway.moralis.io"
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
with moralis_solana.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_solana.TokenApi(api_client)
    network = mainnet # str | The network to query (default to mainnet)
    pair_address = 'pair_address_example' # str | The pair address

    try:
        # Get pair stats
        api_response = api_instance.get_pair_stats(network, pair_address)
        print("The response of TokenApi->get_pair_stats:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_pair_stats: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**| The network to query | [default to mainnet]
 **pair_address** | **str**| The pair address | 

### Return type

[**GetPairStatsResponse**](GetPairStatsResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_snipers_by_pair_address**
> GetSnipersResponse get_snipers_by_pair_address(network, address, blocks_after_creation=blocks_after_creation)

Get snipers by pair address

Gets all snipers

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_solana
from moralis_solana.models.get_snipers_response import GetSnipersResponse
from moralis_solana.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://solana-gateway.moralis.io
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_solana.Configuration(
    host = "https://solana-gateway.moralis.io"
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
with moralis_solana.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_solana.TokenApi(api_client)
    network = mainnet # str | The network to query (default to mainnet)
    address = 'address_example' # str | The address of the pair
    blocks_after_creation = 3.4 # float |  (optional)

    try:
        # Get snipers by pair address
        api_response = api_instance.get_snipers_by_pair_address(network, address, blocks_after_creation=blocks_after_creation)
        print("The response of TokenApi->get_snipers_by_pair_address:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_snipers_by_pair_address: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**| The network to query | [default to mainnet]
 **address** | **str**| The address of the pair | 
 **blocks_after_creation** | **float**|  | [optional] 

### Return type

[**GetSnipersResponse**](GetSnipersResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_swaps_by_pair_address**
> GetSwapsByPairAddressResponse get_swaps_by_pair_address(network, pair_address, from_date=from_date, to_date=to_date, cursor=cursor, limit=limit, order=order, transaction_types=transaction_types)

Get all swap related transactions (buy, sell, add liquidity & remove liquidity) for a specific pair address.

Get all swap related transactions (buy, sell, add liquidity & remove liquidity) for a specific pair address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_solana
from moralis_solana.models.get_swaps_by_pair_address_response import GetSwapsByPairAddressResponse
from moralis_solana.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://solana-gateway.moralis.io
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_solana.Configuration(
    host = "https://solana-gateway.moralis.io"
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
with moralis_solana.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_solana.TokenApi(api_client)
    network = mainnet # str | The network to query (default to mainnet)
    pair_address = 'pair_address_example' # str | The address of the pair
    from_date = 'from_date_example' # str | The starting date (format in seconds or datestring accepted by momentjs) (optional)
    to_date = 'to_date_example' # str | The ending date (format in seconds or datestring accepted by momentjs) (optional)
    cursor = '' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    limit = 100 # float | The limit of result per page (optional) (default to 100)
    order = DESC # str | The order of the results, in ascending (ASC) or descending (DESC). (optional) (default to DESC)
    transaction_types = 'buy,sell,addLiquidity,removeLiquidity' # str | Transaction types to fetch. Possible values: 'buy', 'sell', 'addLiquidity' or 'removeLiquidity' separated by comma (optional) (default to 'buy,sell,addLiquidity,removeLiquidity')

    try:
        # Get all swap related transactions (buy, sell, add liquidity & remove liquidity) for a specific pair address.
        api_response = api_instance.get_swaps_by_pair_address(network, pair_address, from_date=from_date, to_date=to_date, cursor=cursor, limit=limit, order=order, transaction_types=transaction_types)
        print("The response of TokenApi->get_swaps_by_pair_address:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_swaps_by_pair_address: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**| The network to query | [default to mainnet]
 **pair_address** | **str**| The address of the pair | 
 **from_date** | **str**| The starting date (format in seconds or datestring accepted by momentjs) | [optional] 
 **to_date** | **str**| The ending date (format in seconds or datestring accepted by momentjs) | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **limit** | **float**| The limit of result per page | [optional] [default to 100]
 **order** | **str**| The order of the results, in ascending (ASC) or descending (DESC). | [optional] [default to DESC]
 **transaction_types** | **str**| Transaction types to fetch. Possible values: &#39;buy&#39;, &#39;sell&#39;, &#39;addLiquidity&#39; or &#39;removeLiquidity&#39; separated by comma | [optional] [default to &#39;buy,sell,addLiquidity,removeLiquidity&#39;]

### Return type

[**GetSwapsByPairAddressResponse**](GetSwapsByPairAddressResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_swaps_by_token_address**
> GetSwapsByTokenAddressResponseDto get_swaps_by_token_address(network, token_address, from_date=from_date, to_date=to_date, cursor=cursor, limit=limit, order=order, transaction_types=transaction_types)

Get all swap related transactions (buy, sell) for a specific token address.

Get all swap related transactions (buy, sell) for a specific token address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_solana
from moralis_solana.models.get_swaps_by_token_address_response_dto import GetSwapsByTokenAddressResponseDto
from moralis_solana.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://solana-gateway.moralis.io
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_solana.Configuration(
    host = "https://solana-gateway.moralis.io"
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
with moralis_solana.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_solana.TokenApi(api_client)
    network = mainnet # str | The network to query (default to mainnet)
    token_address = 'token_address_example' # str | The address of the token
    from_date = 'from_date_example' # str | The starting date (format in seconds or datestring accepted by momentjs) (optional)
    to_date = 'to_date_example' # str | The ending date (format in seconds or datestring accepted by momentjs) (optional)
    cursor = '' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    limit = 100 # float | The limit of result per page (optional) (default to 100)
    order = DESC # str | The order of the results, in ascending (ASC) or descending (DESC). (optional) (default to DESC)
    transaction_types = 'buy,sell' # str | Transaction types to fetch. Possible values: 'buy','sell' or both separated by comma (optional) (default to 'buy,sell')

    try:
        # Get all swap related transactions (buy, sell) for a specific token address.
        api_response = api_instance.get_swaps_by_token_address(network, token_address, from_date=from_date, to_date=to_date, cursor=cursor, limit=limit, order=order, transaction_types=transaction_types)
        print("The response of TokenApi->get_swaps_by_token_address:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_swaps_by_token_address: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**| The network to query | [default to mainnet]
 **token_address** | **str**| The address of the token | 
 **from_date** | **str**| The starting date (format in seconds or datestring accepted by momentjs) | [optional] 
 **to_date** | **str**| The ending date (format in seconds or datestring accepted by momentjs) | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **limit** | **float**| The limit of result per page | [optional] [default to 100]
 **order** | **str**| The order of the results, in ascending (ASC) or descending (DESC). | [optional] [default to DESC]
 **transaction_types** | **str**| Transaction types to fetch. Possible values: &#39;buy&#39;,&#39;sell&#39; or both separated by comma | [optional] [default to &#39;buy,sell&#39;]

### Return type

[**GetSwapsByTokenAddressResponseDto**](GetSwapsByTokenAddressResponseDto.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_token_metadata**
> TokenMetadata get_token_metadata(network, address)

Get Token metadata

Get the global token metadata for a given network and contract (mint, standard, name, symbol, metaplex).

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_solana
from moralis_solana.models.token_metadata import TokenMetadata
from moralis_solana.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://solana-gateway.moralis.io
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_solana.Configuration(
    host = "https://solana-gateway.moralis.io"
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
with moralis_solana.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_solana.TokenApi(api_client)
    network = mainnet # str | The network to query (default to mainnet)
    address = 'address_example' # str | The address of the contract

    try:
        # Get Token metadata
        api_response = api_instance.get_token_metadata(network, address)
        print("The response of TokenApi->get_token_metadata:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_token_metadata: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**| The network to query | [default to mainnet]
 **address** | **str**| The address of the contract | 

### Return type

[**TokenMetadata**](TokenMetadata.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_token_pairs**
> SupportedPairResponse get_token_pairs(network, address, limit=limit, cursor=cursor)

Get token pairs by address

Get the supported pairs for a specific token address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_solana
from moralis_solana.models.supported_pair_response import SupportedPairResponse
from moralis_solana.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://solana-gateway.moralis.io
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_solana.Configuration(
    host = "https://solana-gateway.moralis.io"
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
with moralis_solana.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_solana.TokenApi(api_client)
    network = mainnet # str | The network to query (default to mainnet)
    address = 'address_example' # str | The address of the contract
    limit = 50 # float | The limit per page (optional) (default to 50)
    cursor = 'cursor_example' # str | The cursor to the next page (optional)

    try:
        # Get token pairs by address
        api_response = api_instance.get_token_pairs(network, address, limit=limit, cursor=cursor)
        print("The response of TokenApi->get_token_pairs:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_token_pairs: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**| The network to query | [default to mainnet]
 **address** | **str**| The address of the contract | 
 **limit** | **float**| The limit per page | [optional] [default to 50]
 **cursor** | **str**| The cursor to the next page | [optional] 

### Return type

[**SupportedPairResponse**](SupportedPairResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_token_price**
> SPLTokenPrice get_token_price(network, address)

Get token price

Gets the token price (usd and native) for a given contract address and network.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_solana
from moralis_solana.models.spl_token_price import SPLTokenPrice
from moralis_solana.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://solana-gateway.moralis.io
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_solana.Configuration(
    host = "https://solana-gateway.moralis.io"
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
with moralis_solana.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_solana.TokenApi(api_client)
    network = mainnet # str | The network to query (default to mainnet)
    address = 'address_example' # str | The address of the token contract

    try:
        # Get token price
        api_response = api_instance.get_token_price(network, address)
        print("The response of TokenApi->get_token_price:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_token_price: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**| The network to query | [default to mainnet]
 **address** | **str**| The address of the token contract | 

### Return type

[**SPLTokenPrice**](SPLTokenPrice.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

