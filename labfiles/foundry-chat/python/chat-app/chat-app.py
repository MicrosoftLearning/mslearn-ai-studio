import os
from dotenv import load_dotenv

# import namespaces
from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider



def main(): 
    # Clear the console
    os.system('cls' if os.name == 'nt' else 'clear')

    try:
        # Get configuration settings 
        load_dotenv()
        azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        model_deployment = os.getenv("MODEL_DEPLOYMENT")

        # Initialize the OpenAI client
        token_provider = get_bearer_token_provider(
            DefaultAzureCredential(), "https://ai.azure.com/.default"
        )

        openai_client = OpenAI(
            base_url=azure_openai_endpoint,
            api_key=token_provider
        )
        
        #track responses
        last_response_id = None

        # Loop until the user wants to quit
        while True:
            input_text = input('\nEnter a prompt (or type "quit" to exit): ')
            if input_text.lower() == "quit":
                break
            if len(input_text) == 0:
                print("Please enter a prompt.")
                continue

            # Get a response using chat completions API
            # completion = openai_client.chat.completions.create(
            #     model=model_deployment,
            #     messages=[
            #         {"role": "system", "content": "You are a helpful AI assistant that answers questions and provides information."},
            #         {"role": "user", "content": input_text}
            #     ]
            # )
            # print(completion.choices[0].message.content)

            #Get a response using responses API
            # response = openai_client.responses.create(
            #     model=model_deployment,
            #     input=input_text,
            #     instructions="You are a helpful AI assistant that answers questions and provides information."
            # )
            # print(response.output_text)

            #Get a response using responses API with tracking
            # response = openai_client.responses.create(
            #     model=model_deployment,
            #     input=input_text,
            #     instructions="You are a helpful AI assistant that answers questions and provides information.",
            #     previous_response_id=last_response_id
            # )
            # print(response.output_text)
            # last_response_id = response.id

            #Get a response using responses API with tracking, streaming
            stream = openai_client.responses.create(
                model=model_deployment,
                input=input_text,
                instructions="You are a helpful AI assistant that answers questions and provides information.",
                previous_response_id=last_response_id,
                stream=True
            )
            for e in stream:
                if e.type == "response.output_text.delta":
                    print(e.delta, end="")
                elif e.type == "response.completed":
                    last_response_id = e.response.id
            print()
            

    except Exception as ex:
        print(ex)

if __name__ == '__main__': 
    main()
