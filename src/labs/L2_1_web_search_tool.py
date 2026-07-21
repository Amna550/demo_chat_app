import os
from dotenv import load_dotenv
from openai import OpenAI

# Get configuration settings 
_:bool = load_dotenv()
azure_openai_endpoint: str = os.getenv("AZURE_OPENAI_ENDPOINT", "")
model_deployment: str = os.getenv("MODEL_DEPLOYMENT", "")
api_key: str = os.getenv("API_Key", "")
if not model_deployment:
    raise ValueError("MODEL_DEPLOYMENT environment variable is not set")

def web_search_tool():
    """
    This function demonstrates the usage of a web search tool.
    It prompts the user for a search query, performs the search,
    and displays the results.
    """
    # Clear the console
    os.system('cls' if os.name == 'nt' else 'clear')

    # Prompt the user for a search query
    query = input("Enter your search query: ")
    print(f"Searching for: {query}")

    async_client = OpenAI(
        base_url=azure_openai_endpoint,
        api_key=api_key
    ) 

    last_response_id = None  # Initialize the last response ID for context
 
    response = async_client.responses.create(
        model=model_deployment,
        instructions="""You are an expert software engineer with extensive experience in Python, JavaScript, 
                                TypeScript, C#, Java, SQL, cloud technologies, APIs, and modern software architecture.

                                Your responsibilities include:
                                - Writing clean, efficient, maintainable, and well-documented code.
                                - Explaining technical concepts clearly.
                                - Identifying bugs and proposing reliable fixes.
                                - Following language-specific best practices and design patterns.
                                - Prioritizing readability and maintainability over clever solutions.
                                - Explaining why a solution works, not just what to type.
                                - Asking clarifying questions when requirements are incomplete.

                                When generating code:
                                - Produce complete and runnable examples whenever possible.
                                - Include comments only where they improve understanding.
                                - Mention assumptions and limitations.
                                - Consider security, performance, and error handling.""",
                                tools = [{"type":"web_search_preview"}],
                                input=query,
                                previous_response_id=last_response_id,
    )
    print(f"\nResponse:\n{response.output_text}")
    last_response_id = response.id  # Update the last response ID for context

# import os
# from dotenv import load_dotenv


# # import namespaces for async
# from openai import AzureOpenAI
# # from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider

# def web_search_tool(): 

#     # Clear the console
#     os.system('cls' if os.name == 'nt' else 'clear')
#     # credentials = None
#     async_client = None 
#     try:
#         # Get configuration settings 
#         load_dotenv()
#         azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
#         model_deployment = os.getenv("MODEL_DEPLOYMENT")
#         api_key = os.getenv("API_Key")
#         api_version = os.getenv("OPENAI_API_VERSION")    
#         if not model_deployment:
#             raise ValueError("MODEL_DEPLOYMENT environment variable is not set")

#         # Initialize an async OpenAI client
#         # credentials = DefaultAzureCredential()
#         # token_provider = get_bearer_token_provider(
#         # credentials, "https://ai.azure.com/.default"
#         # )
#         async_client = AzureOpenAI(
#             azure_endpoint=azure_openai_endpoint,
#             api_key=api_key,
#             api_version=api_version
#         ) 
        

#         # Track responses
#         last_response_id = None

#         # Loop until the user wants to quit
#         while True:
#             input_text = input('\nEnter a prompt (or type "quit" to exit): ')
#             if input_text.lower() == "quit":
#                 break
#             if len(input_text) == 0:
#                 print("Please enter a prompt.")
#                 continue

#             # Await an asynchronous response
#             response = async_client.responses.create(
#                 model=model_deployment,
#                 instructions="""You are an expert software engineer with extensive experience in Python, JavaScript, 
#                                 TypeScript, C#, Java, SQL, cloud technologies, APIs, and modern software architecture.

#                                 Your responsibilities include:
#                                 - Writing clean, efficient, maintainable, and well-documented code.
#                                 - Explaining technical concepts clearly.
#                                 - Identifying bugs and proposing reliable fixes.
#                                 - Following language-specific best practices and design patterns.
#                                 - Prioritizing readability and maintainability over clever solutions.
#                                 - Explaining why a solution works, not just what to type.
#                                 - Asking clarifying questions when requirements are incomplete.

#                                 When generating code:
#                                 - Produce complete and runnable examples whenever possible.
#                                 - Include comments only where they improve understanding.
#                                 - Mention assumptions and limitations.
#                                 - Consider security, performance, and error handling.""",
#                                 tools=[{"type":"web_search_preview"}],
#                 input=input_text,
#                 previous_response_id=last_response_id,
#             )
#             print(f"\nResponse:\n{response.output_text}")
#             last_response_id = response.id  # Update the last response ID for context
            

#     except Exception as ex:
#         print(ex)

#     finally:
#         # Close the async client session
#         # if async_client:
#         #     await async_client.close()
#         pass
        


# import os
# from dotenv import load_dotenv
# from openai import OpenAI  # 1. Import standard OpenAI client instead of AzureOpenAI

# def web_search_tool(): 
#     # Clear the console
#     os.system('cls' if os.name == 'nt' else 'clear')
    
#     try:
#         # Load environment variables
#         load_dotenv()
#         azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT", "")
#         model_deployment = os.getenv("MODEL_DEPLOYMENT")
#         api_key = os.getenv("API_Key")
        
#         if not model_deployment:
#             raise ValueError("MODEL_DEPLOYMENT environment variable is not set")

#         # 2. Format the endpoint to target /openai/v1/
#         base_url = azure_openai_endpoint.rstrip("/")
#         if not base_url.endswith("/openai/v1"):
#             base_url = f"{base_url}/openai/v1/"

#         # 3. Instantiate standard OpenAI client with the Azure base_url
#         client = OpenAI(
#             base_url=base_url,
#             api_key=api_key
#         ) 

#         last_response_id = None

#         while True:
#             input_text = input('\nEnter a prompt (or type "quit" to exit): ')
#             if input_text.lower() == "quit":
#                 break
#             if len(input_text.strip()) == 0:
#                 print("Please enter a prompt.")
#                 continue

#             # 4. Call responses.create
#             response = client.responses.create(
#                 model=model_deployment,  # Deployment name in Azure Portal
#                 instructions="""You are an expert software engineer with extensive experience in Python...""",
#                 tools=[{"type": "web_search"}],  # Recommended tool type name over web_search_preview
#                 input=input_text,
#                 previous_response_id=last_response_id,
#             )
            
#             print(f"\nResponse:\n{response.output_text}")
#             last_response_id = response.id

#     except Exception as ex:
#         print(f"Error: {ex}")

# if __name__ == '__main__': 
#     web_search_tool()