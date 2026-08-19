from google import genai
from google.genai import types
from tools import calculator, get_weather, text_utility, unit_converter
import os


# -----------------------------
# Gemini setup
# -----------------------------

api_key = os.getenv("PLEXIMUS_API_KEY")

if not api_key:
    print("Error: PLEXIMUS_API_KEY is not set.")
    exit()

client = genai.Client(api_key=api_key)


# -----------------------------
# Tool definitions
# -----------------------------

calculator_declaration = types.FunctionDeclaration(
    name="calculator",
    description="Performs mathematical calculations.",
    parameters=types.Schema(
        type="OBJECT",
        properties={
            "expression": types.Schema(
                type="STRING",
                description="A mathematical expression such as 25 * 10"
            )
        },
        required=["expression"]
    )
)


weather_declaration = types.FunctionDeclaration(
    name="get_weather",
    description="Gets the current weather for a city.",
    parameters=types.Schema(
        type="OBJECT",
        properties={
            "city": types.Schema(
                type="STRING",
                description="The name of the city"
            )
        },
        required=["city"]
    )
)


text_declaration = types.FunctionDeclaration(
    name="text_utility",
    description="Performs text operations such as uppercase, lowercase, reverse, counting words, or counting characters.",
    parameters=types.Schema(
        type="OBJECT",
        properties={
            "text": types.Schema(
                type="STRING",
                description="The text to process"
            ),
            "operation": types.Schema(
                type="STRING",
                description="The operation: uppercase, lowercase, reverse, count_words, or count_characters"
            )
        },
        required=["text", "operation"]
    )
)


unit_declaration = types.FunctionDeclaration(
    name="unit_converter",
    description="Converts values between units of length, weight, and temperature.",
    parameters=types.Schema(
        type="OBJECT",
        properties={
            "value": types.Schema(
                type="NUMBER",
                description="The numerical value to convert"
            ),
            "from_unit": types.Schema(
                type="STRING",
                description="The unit to convert from"
            ),
            "to_unit": types.Schema(
                type="STRING",
                description="The unit to convert to"
            )
        },
        required=["value", "from_unit", "to_unit"]
    )
)


tools = types.Tool(
    function_declarations=[
        calculator_declaration,
        weather_declaration,
        text_declaration,
        unit_declaration
    ]
)


# -----------------------------
# Continuous agent
# -----------------------------

print("====================================")
print("      PLEXIMUS AI AGENT")
print("====================================")
print("Available tools:")
print("1. Calculator")
print("2. Weather")
print("3. Text Utility")
print("4. Unit Converter")
print("\nType 'exit' to stop.\n")


while True:

    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break


    # -----------------------------
    # Ask Gemini
    # -----------------------------

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=user_input,
        config=types.GenerateContentConfig(
            tools=[tools]
        )
    )


    # -----------------------------
    # Tool selected
    # -----------------------------

    if response.function_calls:

        function_call = response.function_calls[0]

        tool_name = function_call.name
        arguments = function_call.args

        print("\nTool selected:", tool_name)

        if tool_name == "calculator":

            result = calculator(
                arguments["expression"]
            )

        elif tool_name == "get_weather":

            result = get_weather(
                arguments["city"]
            )

        elif tool_name == "text_utility":

            result = text_utility(
                arguments["text"],
                arguments["operation"]
            )

        elif tool_name == "unit_converter":

            result = unit_converter(
                arguments["value"],
                arguments["from_unit"],
                arguments["to_unit"]
            )

        else:

            result = "Unknown tool."

        print("Tool result:", result)

        # Send the tool result back to Gemini
        tool_response = types.Part.from_function_response(
            name=tool_name,
            response={"result": result}
        )

        final_response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=[
                user_input,
                response.candidates[0].content,
                tool_response
            ],
            config=types.GenerateContentConfig(
                tools=[tools]
            )
        )

        print("\nGemini:", final_response.text)

    # -----------------------------
    # No tool needed
    # -----------------------------

    else:

        print("\nGemini:", response.text)