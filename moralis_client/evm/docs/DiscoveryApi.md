# moralis_evm.DiscoveryApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_blue_chip_tokens**](DiscoveryApi.md#get_blue_chip_tokens) | **GET** /discovery/tokens/blue-chip | Get tokens with blue chip
[**get_buying_pressure_tokens**](DiscoveryApi.md#get_buying_pressure_tokens) | **GET** /discovery/tokens/buying-pressure | Get tokens with buying pressure
[**get_discovery_token**](DiscoveryApi.md#get_discovery_token) | **GET** /discovery/token | Get token details
[**get_experienced_buyers_tokens**](DiscoveryApi.md#get_experienced_buyers_tokens) | **GET** /discovery/tokens/experienced-buyers | Get tokens with experienced buyers
[**get_filtered_tokens**](DiscoveryApi.md#get_filtered_tokens) | **POST** /discovery/tokens | Returns a list of tokens that match the specified filters and criteria.
[**get_rising_liquidity_tokens**](DiscoveryApi.md#get_rising_liquidity_tokens) | **GET** /discovery/tokens/rising-liquidity | Get tokens with rising liquidity
[**get_risky_bets_tokens**](DiscoveryApi.md#get_risky_bets_tokens) | **GET** /discovery/tokens/risky-bets | Get tokens with risky bets
[**get_solid_performers_tokens**](DiscoveryApi.md#get_solid_performers_tokens) | **GET** /discovery/tokens/solid-performers | Get tokens with solid performance
[**get_top_gainers_tokens**](DiscoveryApi.md#get_top_gainers_tokens) | **GET** /discovery/tokens/top-gainers | Get tokens with top gainers
[**get_top_losers_tokens**](DiscoveryApi.md#get_top_losers_tokens) | **GET** /discovery/tokens/top-losers | Get tokens with top losers
[**get_trending_tokens**](DiscoveryApi.md#get_trending_tokens) | **GET** /discovery/tokens/trending | Get trending tokens


# **get_blue_chip_tokens**
> List[DiscoveryTokensInner] get_blue_chip_tokens(chain=chain, min_market_cap=min_market_cap, security_score=security_score, min_token_age_in_days=min_token_age_in_days, time_frame=time_frame)

Get tokens with blue chip

Get tokens with blue chip

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.discovery_api_chains_list import DiscoveryApiChainsList
from moralis_evm.models.discovery_supported_time_frames import DiscoverySupportedTimeFrames
from moralis_evm.models.discovery_tokens_inner import DiscoveryTokensInner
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
    api_instance = moralis_evm.DiscoveryApi(api_client)
    chain = moralis_evm.DiscoveryApiChainsList() # DiscoveryApiChainsList | The chain to query (optional)
    min_market_cap = 150000000 # float | The minimum market cap in usd of a token (optional)
    security_score = 80 # float | The minimum security score of a token (optional)
    min_token_age_in_days = 180 # float | The minimum age of token in days (optional)
    time_frame = moralis_evm.DiscoverySupportedTimeFrames() # DiscoverySupportedTimeFrames | The time frame used for price percent change ordering in response (optional)

    try:
        # Get tokens with blue chip
        api_response = api_instance.get_blue_chip_tokens(chain=chain, min_market_cap=min_market_cap, security_score=security_score, min_token_age_in_days=min_token_age_in_days, time_frame=time_frame)
        print("The response of DiscoveryApi->get_blue_chip_tokens:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DiscoveryApi->get_blue_chip_tokens: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | [**DiscoveryApiChainsList**](.md)| The chain to query | [optional] 
 **min_market_cap** | **float**| The minimum market cap in usd of a token | [optional] 
 **security_score** | **float**| The minimum security score of a token | [optional] 
 **min_token_age_in_days** | **float**| The minimum age of token in days | [optional] 
 **time_frame** | [**DiscoverySupportedTimeFrames**](.md)| The time frame used for price percent change ordering in response | [optional] 

### Return type

[**List[DiscoveryTokensInner]**](DiscoveryTokensInner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the token details |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_buying_pressure_tokens**
> List[DiscoveryTokensInner] get_buying_pressure_tokens(chain=chain, one_month_net_volume_change_usd=one_month_net_volume_change_usd, min_market_cap=min_market_cap, twitter_followers=twitter_followers, one_month_volume_change_usd=one_month_volume_change_usd, security_score=security_score, one_month_price_percent_change_usd=one_month_price_percent_change_usd)

Get tokens with buying pressure

Get tokens with buying pressure

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.discovery_api_chains_list import DiscoveryApiChainsList
from moralis_evm.models.discovery_tokens_inner import DiscoveryTokensInner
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
    api_instance = moralis_evm.DiscoveryApi(api_client)
    chain = moralis_evm.DiscoveryApiChainsList() # DiscoveryApiChainsList | The chain to query (optional)
    one_month_net_volume_change_usd = 1000000 # float | The minimum one month net volume change in usd of a token (optional)
    min_market_cap = 100000000 # float | The minimum market cap in usd of a token (optional)
    twitter_followers = 10000 # float | The minimum twitter followers of a token (optional)
    one_month_volume_change_usd = 10000 # float | The minimum one month volume change in usd of a token (optional)
    security_score = 70 # float | The minimum security score of a token (optional)
    one_month_price_percent_change_usd = 0 # float | The minimum one month price percent change of a token (optional)

    try:
        # Get tokens with buying pressure
        api_response = api_instance.get_buying_pressure_tokens(chain=chain, one_month_net_volume_change_usd=one_month_net_volume_change_usd, min_market_cap=min_market_cap, twitter_followers=twitter_followers, one_month_volume_change_usd=one_month_volume_change_usd, security_score=security_score, one_month_price_percent_change_usd=one_month_price_percent_change_usd)
        print("The response of DiscoveryApi->get_buying_pressure_tokens:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DiscoveryApi->get_buying_pressure_tokens: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | [**DiscoveryApiChainsList**](.md)| The chain to query | [optional] 
 **one_month_net_volume_change_usd** | **float**| The minimum one month net volume change in usd of a token | [optional] 
 **min_market_cap** | **float**| The minimum market cap in usd of a token | [optional] 
 **twitter_followers** | **float**| The minimum twitter followers of a token | [optional] 
 **one_month_volume_change_usd** | **float**| The minimum one month volume change in usd of a token | [optional] 
 **security_score** | **float**| The minimum security score of a token | [optional] 
 **one_month_price_percent_change_usd** | **float**| The minimum one month price percent change of a token | [optional] 

### Return type

[**List[DiscoveryTokensInner]**](DiscoveryTokensInner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the token details |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_discovery_token**
> DiscoveryToken get_discovery_token(chain, token_address)

Get token details

Get token details

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.discovery_api_chains_list import DiscoveryApiChainsList
from moralis_evm.models.discovery_token import DiscoveryToken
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
    api_instance = moralis_evm.DiscoveryApi(api_client)
    chain = moralis_evm.DiscoveryApiChainsList() # DiscoveryApiChainsList | The chain to query
    token_address = '0x9f8f72aa9304c8b593d555f12ef6589cc3a579a2' # str | The address of the token

    try:
        # Get token details
        api_response = api_instance.get_discovery_token(chain, token_address)
        print("The response of DiscoveryApi->get_discovery_token:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DiscoveryApi->get_discovery_token: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | [**DiscoveryApiChainsList**](.md)| The chain to query | 
 **token_address** | **str**| The address of the token | 

### Return type

[**DiscoveryToken**](DiscoveryToken.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the token details |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_experienced_buyers_tokens**
> List[DiscoveryTokensInner] get_experienced_buyers_tokens(chain=chain, one_week_experienced_net_buyers_change=one_week_experienced_net_buyers_change, min_market_cap=min_market_cap, security_score=security_score)

Get tokens with experienced buyers

Get tokens with experienced buyers

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.discovery_api_chains_list import DiscoveryApiChainsList
from moralis_evm.models.discovery_tokens_inner import DiscoveryTokensInner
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
    api_instance = moralis_evm.DiscoveryApi(api_client)
    chain = moralis_evm.DiscoveryApiChainsList() # DiscoveryApiChainsList | The chain to query (optional)
    one_week_experienced_net_buyers_change = 150 # float | The minimum one week experienced buyers change of a token (optional)
    min_market_cap = 10000000 # float | The minimum market cap in usd of a token (optional)
    security_score = 80 # float | The minimum security score of a token (optional)

    try:
        # Get tokens with experienced buyers
        api_response = api_instance.get_experienced_buyers_tokens(chain=chain, one_week_experienced_net_buyers_change=one_week_experienced_net_buyers_change, min_market_cap=min_market_cap, security_score=security_score)
        print("The response of DiscoveryApi->get_experienced_buyers_tokens:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DiscoveryApi->get_experienced_buyers_tokens: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | [**DiscoveryApiChainsList**](.md)| The chain to query | [optional] 
 **one_week_experienced_net_buyers_change** | **float**| The minimum one week experienced buyers change of a token | [optional] 
 **min_market_cap** | **float**| The minimum market cap in usd of a token | [optional] 
 **security_score** | **float**| The minimum security score of a token | [optional] 

### Return type

[**List[DiscoveryTokensInner]**](DiscoveryTokensInner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the token details |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_filtered_tokens**
> GetFilteredTokens200Response get_filtered_tokens(get_filtered_tokens_request)

Returns a list of tokens that match the specified filters and criteria.

Returns a list of tokens that match the specified filters and criteria.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.get_filtered_tokens200_response import GetFilteredTokens200Response
from moralis_evm.models.get_filtered_tokens_request import GetFilteredTokensRequest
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
    api_instance = moralis_evm.DiscoveryApi(api_client)
    get_filtered_tokens_request = moralis_evm.GetFilteredTokensRequest() # GetFilteredTokensRequest | 

    try:
        # Returns a list of tokens that match the specified filters and criteria.
        api_response = api_instance.get_filtered_tokens(get_filtered_tokens_request)
        print("The response of DiscoveryApi->get_filtered_tokens:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DiscoveryApi->get_filtered_tokens: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **get_filtered_tokens_request** | [**GetFilteredTokensRequest**](GetFilteredTokensRequest.md)|  | 

### Return type

[**GetFilteredTokens200Response**](GetFilteredTokens200Response.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the token details |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_rising_liquidity_tokens**
> List[DiscoveryTokensInner] get_rising_liquidity_tokens(chain=chain, one_month_liquidity_change_usd=one_month_liquidity_change_usd, min_market_cap=min_market_cap, twitter_followers=twitter_followers, one_month_volume_change_usd=one_month_volume_change_usd, security_score=security_score, one_month_price_percent_change_usd=one_month_price_percent_change_usd)

Get tokens with rising liquidity

Get tokens with rising liquidity

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.discovery_api_chains_list import DiscoveryApiChainsList
from moralis_evm.models.discovery_tokens_inner import DiscoveryTokensInner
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
    api_instance = moralis_evm.DiscoveryApi(api_client)
    chain = moralis_evm.DiscoveryApiChainsList() # DiscoveryApiChainsList | The chain to query (optional)
    one_month_liquidity_change_usd = 500000 # float | The minimum one month liquidity change in usd of a token (optional)
    min_market_cap = 100000000 # float | The minimum market cap in usd of a token (optional)
    twitter_followers = 10000 # float | The minimum twitter followers of a token (optional)
    one_month_volume_change_usd = 10000 # float | The minimum one month volume change in usd of a token (optional)
    security_score = 70 # float | The minimum security score of a token (optional)
    one_month_price_percent_change_usd = 0 # float | The minimum one month price percent change of a token (optional)

    try:
        # Get tokens with rising liquidity
        api_response = api_instance.get_rising_liquidity_tokens(chain=chain, one_month_liquidity_change_usd=one_month_liquidity_change_usd, min_market_cap=min_market_cap, twitter_followers=twitter_followers, one_month_volume_change_usd=one_month_volume_change_usd, security_score=security_score, one_month_price_percent_change_usd=one_month_price_percent_change_usd)
        print("The response of DiscoveryApi->get_rising_liquidity_tokens:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DiscoveryApi->get_rising_liquidity_tokens: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | [**DiscoveryApiChainsList**](.md)| The chain to query | [optional] 
 **one_month_liquidity_change_usd** | **float**| The minimum one month liquidity change in usd of a token | [optional] 
 **min_market_cap** | **float**| The minimum market cap in usd of a token | [optional] 
 **twitter_followers** | **float**| The minimum twitter followers of a token | [optional] 
 **one_month_volume_change_usd** | **float**| The minimum one month volume change in usd of a token | [optional] 
 **security_score** | **float**| The minimum security score of a token | [optional] 
 **one_month_price_percent_change_usd** | **float**| The minimum one month price percent change of a token | [optional] 

### Return type

[**List[DiscoveryTokensInner]**](DiscoveryTokensInner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the token details |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_risky_bets_tokens**
> List[DiscoveryTokensInner] get_risky_bets_tokens(chain=chain, max_market_cap=max_market_cap, one_week_holders_change=one_week_holders_change, one_week_net_volume_change_usd=one_week_net_volume_change_usd, one_month_volume_change_usd=one_month_volume_change_usd, security_score=security_score, one_month_price_percent_change_usd=one_month_price_percent_change_usd)

Get tokens with risky bets

Get tokens with risky bets

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.discovery_api_chains_list import DiscoveryApiChainsList
from moralis_evm.models.discovery_tokens_inner import DiscoveryTokensInner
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
    api_instance = moralis_evm.DiscoveryApi(api_client)
    chain = moralis_evm.DiscoveryApiChainsList() # DiscoveryApiChainsList | The chain to query (optional)
    max_market_cap = 10000000 # float | The maximum market cap in usd of a token (optional)
    one_week_holders_change = 25 # float | The minimum one week holders change of a token (optional)
    one_week_net_volume_change_usd = 500 # float | The minimum one week net volume change in usd of a token (optional)
    one_month_volume_change_usd = 10000 # float | The minimum one month volume change in usd of a token (optional)
    security_score = 70 # float | The minimum security score of a token (optional)
    one_month_price_percent_change_usd = 0 # float | The minimum one month price percent change of a token (optional)

    try:
        # Get tokens with risky bets
        api_response = api_instance.get_risky_bets_tokens(chain=chain, max_market_cap=max_market_cap, one_week_holders_change=one_week_holders_change, one_week_net_volume_change_usd=one_week_net_volume_change_usd, one_month_volume_change_usd=one_month_volume_change_usd, security_score=security_score, one_month_price_percent_change_usd=one_month_price_percent_change_usd)
        print("The response of DiscoveryApi->get_risky_bets_tokens:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DiscoveryApi->get_risky_bets_tokens: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | [**DiscoveryApiChainsList**](.md)| The chain to query | [optional] 
 **max_market_cap** | **float**| The maximum market cap in usd of a token | [optional] 
 **one_week_holders_change** | **float**| The minimum one week holders change of a token | [optional] 
 **one_week_net_volume_change_usd** | **float**| The minimum one week net volume change in usd of a token | [optional] 
 **one_month_volume_change_usd** | **float**| The minimum one month volume change in usd of a token | [optional] 
 **security_score** | **float**| The minimum security score of a token | [optional] 
 **one_month_price_percent_change_usd** | **float**| The minimum one month price percent change of a token | [optional] 

### Return type

[**List[DiscoveryTokensInner]**](DiscoveryTokensInner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the token details |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_solid_performers_tokens**
> List[DiscoveryTokensInner] get_solid_performers_tokens(chain=chain, one_month_net_volume_change_usd=one_month_net_volume_change_usd, one_week_net_volume_change_usd=one_week_net_volume_change_usd, one_day_net_volume_change_usd=one_day_net_volume_change_usd, one_month_volume_change_usd=one_month_volume_change_usd, security_score=security_score, one_month_price_percent_change_usd=one_month_price_percent_change_usd)

Get tokens with solid performance

Get tokens with solid performance

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.discovery_api_chains_list import DiscoveryApiChainsList
from moralis_evm.models.discovery_tokens_inner import DiscoveryTokensInner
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
    api_instance = moralis_evm.DiscoveryApi(api_client)
    chain = moralis_evm.DiscoveryApiChainsList() # DiscoveryApiChainsList | The chain to query (optional)
    one_month_net_volume_change_usd = 100000 # float | The minimum one month net volume change in usd of a token (optional)
    one_week_net_volume_change_usd = 10000 # float | The minimum one week net volume change in usd of a token (optional)
    one_day_net_volume_change_usd = 0 # float | The minimum one day net volume change in usd of a token (optional)
    one_month_volume_change_usd = 10000 # float | The minimum one month volume change in usd of a token (optional)
    security_score = 80 # float | The minimum security score of a token (optional)
    one_month_price_percent_change_usd = 0 # float | The minimum one month price percent change of a token (optional)

    try:
        # Get tokens with solid performance
        api_response = api_instance.get_solid_performers_tokens(chain=chain, one_month_net_volume_change_usd=one_month_net_volume_change_usd, one_week_net_volume_change_usd=one_week_net_volume_change_usd, one_day_net_volume_change_usd=one_day_net_volume_change_usd, one_month_volume_change_usd=one_month_volume_change_usd, security_score=security_score, one_month_price_percent_change_usd=one_month_price_percent_change_usd)
        print("The response of DiscoveryApi->get_solid_performers_tokens:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DiscoveryApi->get_solid_performers_tokens: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | [**DiscoveryApiChainsList**](.md)| The chain to query | [optional] 
 **one_month_net_volume_change_usd** | **float**| The minimum one month net volume change in usd of a token | [optional] 
 **one_week_net_volume_change_usd** | **float**| The minimum one week net volume change in usd of a token | [optional] 
 **one_day_net_volume_change_usd** | **float**| The minimum one day net volume change in usd of a token | [optional] 
 **one_month_volume_change_usd** | **float**| The minimum one month volume change in usd of a token | [optional] 
 **security_score** | **float**| The minimum security score of a token | [optional] 
 **one_month_price_percent_change_usd** | **float**| The minimum one month price percent change of a token | [optional] 

### Return type

[**List[DiscoveryTokensInner]**](DiscoveryTokensInner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the token details |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_top_gainers_tokens**
> List[DiscoveryTokensInner] get_top_gainers_tokens(chain=chain, min_market_cap=min_market_cap, security_score=security_score, time_frame=time_frame)

Get tokens with top gainers

Get tokens with top gainers

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.discovery_api_chains_list import DiscoveryApiChainsList
from moralis_evm.models.discovery_supported_time_frames import DiscoverySupportedTimeFrames
from moralis_evm.models.discovery_tokens_inner import DiscoveryTokensInner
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
    api_instance = moralis_evm.DiscoveryApi(api_client)
    chain = moralis_evm.DiscoveryApiChainsList() # DiscoveryApiChainsList | The chain to query (optional)
    min_market_cap = 50000000 # float | The minimum market cap in usd of a token (optional)
    security_score = 80 # float | The minimum security score of a token (optional)
    time_frame = moralis_evm.DiscoverySupportedTimeFrames() # DiscoverySupportedTimeFrames | The time frame used for price percent change ordering in response (optional)

    try:
        # Get tokens with top gainers
        api_response = api_instance.get_top_gainers_tokens(chain=chain, min_market_cap=min_market_cap, security_score=security_score, time_frame=time_frame)
        print("The response of DiscoveryApi->get_top_gainers_tokens:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DiscoveryApi->get_top_gainers_tokens: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | [**DiscoveryApiChainsList**](.md)| The chain to query | [optional] 
 **min_market_cap** | **float**| The minimum market cap in usd of a token | [optional] 
 **security_score** | **float**| The minimum security score of a token | [optional] 
 **time_frame** | [**DiscoverySupportedTimeFrames**](.md)| The time frame used for price percent change ordering in response | [optional] 

### Return type

[**List[DiscoveryTokensInner]**](DiscoveryTokensInner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the token details |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_top_losers_tokens**
> List[DiscoveryTokensInner] get_top_losers_tokens(chain=chain, min_market_cap=min_market_cap, security_score=security_score, time_frame=time_frame)

Get tokens with top losers

Get tokens with top losers

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.discovery_api_chains_list import DiscoveryApiChainsList
from moralis_evm.models.discovery_supported_time_frames import DiscoverySupportedTimeFrames
from moralis_evm.models.discovery_tokens_inner import DiscoveryTokensInner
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
    api_instance = moralis_evm.DiscoveryApi(api_client)
    chain = moralis_evm.DiscoveryApiChainsList() # DiscoveryApiChainsList | The chain to query (optional)
    min_market_cap = 50000000 # float | The minimum market cap in usd of a token (optional)
    security_score = 80 # float | The minimum security score of a token (optional)
    time_frame = moralis_evm.DiscoverySupportedTimeFrames() # DiscoverySupportedTimeFrames | The time frame used for price percent change ordering in response (optional)

    try:
        # Get tokens with top losers
        api_response = api_instance.get_top_losers_tokens(chain=chain, min_market_cap=min_market_cap, security_score=security_score, time_frame=time_frame)
        print("The response of DiscoveryApi->get_top_losers_tokens:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DiscoveryApi->get_top_losers_tokens: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | [**DiscoveryApiChainsList**](.md)| The chain to query | [optional] 
 **min_market_cap** | **float**| The minimum market cap in usd of a token | [optional] 
 **security_score** | **float**| The minimum security score of a token | [optional] 
 **time_frame** | [**DiscoverySupportedTimeFrames**](.md)| The time frame used for price percent change ordering in response | [optional] 

### Return type

[**List[DiscoveryTokensInner]**](DiscoveryTokensInner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the token details |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_trending_tokens**
> List[DiscoveryTokensInner] get_trending_tokens(chain=chain, min_market_cap=min_market_cap, security_score=security_score)

Get trending tokens

Get trending tokens

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.discovery_api_chains_list import DiscoveryApiChainsList
from moralis_evm.models.discovery_tokens_inner import DiscoveryTokensInner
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
    api_instance = moralis_evm.DiscoveryApi(api_client)
    chain = moralis_evm.DiscoveryApiChainsList() # DiscoveryApiChainsList | The chain to query (optional)
    min_market_cap = 50000000 # float | The minimum market cap in usd of a token (optional)
    security_score = 80 # float | The minimum security score of a token (optional)

    try:
        # Get trending tokens
        api_response = api_instance.get_trending_tokens(chain=chain, min_market_cap=min_market_cap, security_score=security_score)
        print("The response of DiscoveryApi->get_trending_tokens:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DiscoveryApi->get_trending_tokens: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | [**DiscoveryApiChainsList**](.md)| The chain to query | [optional] 
 **min_market_cap** | **float**| The minimum market cap in usd of a token | [optional] 
 **security_score** | **float**| The minimum security score of a token | [optional] 

### Return type

[**List[DiscoveryTokensInner]**](DiscoveryTokensInner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the token details |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

