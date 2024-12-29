# moralis_evm.UtilsApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**endpoint_weights**](UtilsApi.md#endpoint_weights) | **GET** /info/endpointWeights | Get weights of endpoints
[**review_contracts**](UtilsApi.md#review_contracts) | **POST** /contracts-review | Review contracts
[**run_contract_function**](UtilsApi.md#run_contract_function) | **POST** /{address}/function | Run contract function
[**web3_api_version**](UtilsApi.md#web3_api_version) | **GET** /web3/version | Get API version


# **endpoint_weights**
> List[EndpointWeights] endpoint_weights()

Get weights of endpoints

Get the cost and rate limit for each API endpoint.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.endpoint_weights import EndpointWeights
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
    api_instance = moralis_evm.UtilsApi(api_client)

    try:
        # Get weights of endpoints
        api_response = api_instance.endpoint_weights()
        print("The response of UtilsApi->endpoint_weights:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UtilsApi->endpoint_weights: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[EndpointWeights]**](EndpointWeights.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The cost and rate limit for each API endpoint. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **review_contracts**
> ReviewContracts200Response review_contracts(contracts_review_dto, chain=chain)

Review contracts

Review contracts as spam or not spam

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.contracts_review_dto import ContractsReviewDto
from moralis_evm.models.review_contracts200_response import ReviewContracts200Response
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
    api_instance = moralis_evm.UtilsApi(api_client)
    contracts_review_dto = moralis_evm.ContractsReviewDto() # ContractsReviewDto | Body
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Review contracts
        api_response = api_instance.review_contracts(contracts_review_dto, chain=chain)
        print("The response of UtilsApi->review_contracts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UtilsApi->review_contracts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **contracts_review_dto** | [**ContractsReviewDto**](ContractsReviewDto.md)| Body | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**ReviewContracts200Response**](ReviewContracts200Response.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a message acknowledging the report |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **run_contract_function**
> str run_contract_function(address, function_name, run_contract_dto, chain=chain)

Run contract function

Run a given function of a contract ABI and retrieve readonly data. [Try it with Swagger](https://deep-index.moralis.io/api-docs-2.1/#/Utils/runContractFunction).

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.run_contract_dto import RunContractDto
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
    api_instance = moralis_evm.UtilsApi(api_client)
    address = 'address_example' # str | The address of the contract
    function_name = 'function_name_example' # str | The function name of the contract
    run_contract_dto = moralis_evm.RunContractDto() # RunContractDto | Body
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Run contract function
        api_response = api_instance.run_contract_function(address, function_name, run_contract_dto, chain=chain)
        print("The response of UtilsApi->run_contract_function:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UtilsApi->run_contract_function: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the contract | 
 **function_name** | **str**| The function name of the contract | 
 **run_contract_dto** | [**RunContractDto**](RunContractDto.md)| Body | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

**str**

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns response of the function executed |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **web3_api_version**
> Web3version web3_api_version()

Get API version

Get the current version of the Moralis Web3 API.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.web3version import Web3version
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
    api_instance = moralis_evm.UtilsApi(api_client)

    try:
        # Get API version
        api_response = api_instance.web3_api_version()
        print("The response of UtilsApi->web3_api_version:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UtilsApi->web3_api_version: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**Web3version**](Web3version.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Get the current version of the Moralis Web3 API. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

