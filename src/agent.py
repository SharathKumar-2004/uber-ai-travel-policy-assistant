
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from src.eligibility_tool import check_employee_eligibility
from src.trip_validator import validate_trip
from src.reimbursement import calculate_reimbursement

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)


# 1. Define tool schemas

eligibility_function = types.FunctionDeclaration(
    name="check_employee_eligibility",
    description="Check an employee's company travel eligibility.",
    parameters={
        "type": "OBJECT",
        "properties": {
            "employee_id": {
                "type": "STRING",
                "description": "Employee ID, such as EMP002"
            }
        },
        "required": ["employee_id"]
    }
)

trip_function = types.FunctionDeclaration(
    name="validate_trip",
    description="Validate a business trip against the standard country limit.",
    parameters={
        "type": "OBJECT",
        "properties": {
            "country": {
                "type": "STRING",
                "description": "India or USA"
            },
            "amount": {
                "type": "NUMBER",
                "description": "Trip amount in the country's currency"
            },
            "purpose": {
                "type": "STRING",
                "description": "Purpose of the trip"
            }
        },
        "required": ["country", "amount", "purpose"]
    }
)

reimbursement_function = types.FunctionDeclaration(
    name="calculate_reimbursement",
    description="Calculate the standard-limit reimbursement and excess amount.",
    parameters={
        "type": "OBJECT",
        "properties": {
            "country": {
                "type": "STRING",
                "description": "India or USA"
            },
            "amount": {
                "type": "NUMBER",
                "description": "Claimed amount in the country's currency"
            }
        },
        "required": ["country", "amount"]
    }
)


# 2. Register all three functions

tool = types.Tool(
    function_declarations=[
        eligibility_function,
        trip_function,
        reimbursement_function
    ]
)


# 3. Map function names to Python functions

AVAILABLE_FUNCTIONS = {
    "check_employee_eligibility": check_employee_eligibility,
    "validate_trip": validate_trip,
    "calculate_reimbursement": calculate_reimbursement
}


# 4. Execute the selected tool

def execute_tool(function_name, arguments):

    if function_name not in AVAILABLE_FUNCTIONS:
        return {"error": "Unknown tool requested."}

    try:
        function = AVAILABLE_FUNCTIONS[function_name]
        return function(**arguments)

    except (TypeError, ValueError) as error:
        return {"error": str(error)}


# 5. Ask Gemini and handle its function call

def ask_agent(question):

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=question,
        config=types.GenerateContentConfig(
            tools=[tool]
        )
    )

    function_calls = response.function_calls

    # If no tool is requested, return Gemini's normal response
    if not function_calls:
        return response.text

    # Execute requested tools
    function_responses = []

    for function_call in function_calls:

        result = execute_tool(
            function_call.name,
            function_call.args
        )

        print("\nTOOL EXECUTED:", function_call.name)
        print("TOOL RESULT:", result)

        function_responses.append(
            types.Part.from_function_response(
                name=function_call.name,
                response={"result": result}
            )
        )

    # Send tool results back to Gemini
    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=question)]
        ),
        response.candidates[0].content,
        types.Content(
            role="user",
            parts=function_responses
        )
    ]

    final_response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=types.GenerateContentConfig(
            tools=[tool]
        )
    )

    return final_response.text


if __name__ == "__main__":

    question = "Is employee EMP002 eligible for travel?"

    answer = ask_agent(question)

    print("\nFINAL ANSWER:")
    print(answer)
