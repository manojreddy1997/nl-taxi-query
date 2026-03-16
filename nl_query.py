import pandas as pd
# Load env variables and create client
from dotenv import load_dotenv
from anthropic import Anthropic
from anthropic.types import ToolParam
import json



load_dotenv()

client = Anthropic()
model = "claude-haiku-4-5"


taxi_schema = {
    "name": "query_taxi_data",
    "description": "Query the NYC taxi dataset to answer questions about trips.",
    "input_schema": {
        "type": "object",
        "properties": {
            "date_time": {
                "type": "string",
                "description": "Timestamp of the taxi trip"
            },
            "latitude": {
                "type": "string",
                "description": "Latitude coordinate of the trip"
            },
            "longitude": {
                "type": "string",
                "description": "Longitude coordinate of the trip"
            }
        },
        "required": ["date_time", "latitude", "longitude"]
    }
}

def taxi_query(date_time, latitude, longitude):
    df= pd.read_csv("/Cli_Mini_project/taxi.csv")

    result_dataset=df[(df['Date/Time']==date_time) & (df['Lat']==latitude) & (df['Lon']==longitude)]

    return result_dataset

def add_user_message(messages, message):
    messages.append({"role": "user", "content": message})
    return messages

def add_assistant_message(messages, message):
    messages.append({"role": "assistant", "content": message})
    return messages

def text_from_message(message):
    return "\n".join([block.text for block in message.content if block.type == "text"])

def chat( messages, system=None,temperature=1.0, stop_sequences=[], tools=None,  tool_choice=None):
    
       params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": temperature,
        "stop_sequences": stop_sequences,
    }

       if tools:
           params["tools"] = tools

       if tool_choice:
            params["tool_choice"]= tool_choice

       if system:
        params["system"] = system

        message = client.messages.create(**params)
        return message
def run_tool(tool_name, tool_input):
    if tool_name == "taxi_query":
        return taxi_query(**tool_input)
    
def run_tools(message):
   
    tool_requests = [block for block in message.content if block.type == "tool_use"]
    tool_result_blocks = []
    for tool_request in tool_requests:

        try:
            tool_output= run_tool(tool_request.name, tool_request.input)
            tool_result_block={
                "type": "tool_result",
                "tool_use_id": tool_request.id,
                "content": json.dumps(tool_output),
                "is_error": False
            }
        except Exception as e:
            tool_result_block={
                "type": "tool_result",
                "tool_use_id": tool_request.id,
                "content": str(e),
                "is_error": True
            }
        tool_result_blocks.append(tool_result_block)
    return tool_result_blocks


def run_conversation():
    messages = []
    while True:
        user_input = input("Ask a question about the NYC taxi dataset: ")
        messages = add_user_message(messages, user_input)

        response = chat(
            messages=messages,
            system="You are a helpful assistant that answers questions about NYC taxi data. Always use the query_taxi_data tool to look up data before answering.",
            tools=[taxi_schema],
            tool_choice={"type": "any"}  # forces Claude to always use a tool
        )

        messages = add_assistant_message(messages, response.content)

        # Handle tool calls
        if response.stop_reason == "tool_use":
            tool_results = run_tools(response)
            messages = add_user_message(messages, tool_results)

            # Get final response from Claude
            final_response = chat(
                messages=messages,
                system="You are a helpful assistant that answers questions about NYC taxi data.",
                tools=[taxi_schema]
            )
            messages = add_assistant_message(messages, final_response.content)
            print(text_from_message(final_response))
        else:
            print(text_from_message(response))

run_conversation()
#2014-04-01 00:11:00,40.769,-73.9549









