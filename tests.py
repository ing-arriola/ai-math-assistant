from main import run_agent
import json

# Test Cases
test_cases = [
    {
        "query": "Subtract 100, 20, and 10.",
        "expected": {"result": 70},
        "description": "Testing subtraction tool with sequential subtraction."
    },
    {
        "query": "Multiply 2, 3, and 4.",
        "expected": {"result": 24},
        "description": "Testing multiplication tool for a list of numbers."
    },
    {
        "query": "Divide 100 by 5 and then by 2.",
        "expected": {"result": 10.0},
        "description": "Testing division tool with sequential division."
    },
    {
        "query": "Subtract 50 from 20.",
        "expected": {"result": -30},
        "description": "Testing subtraction tool with negative results."
    }
]

def main():
    agent = run_agent()
    correct_tasks = []
    # Corrected test execution
    for index, test in enumerate(test_cases, start=1):
        query = test["query"]
        expected_result = test["expected"]["result"]  # Extract just the value
        
        print(f"\n--- Test Case {index}: {test['description']} ---")
        print(f"Query: {query}")
        
        # Properly format the input
        response = agent.invoke({"messages": [("human", query)]})
        
        # Find the tool message in the response
        tool_message = None
        for msg in response["messages"]:
            if hasattr(msg, 'name') and msg.name in ['add_numbers', 'subtract_numbers', 'multiply_numbers', 'divide_numbers']:
                tool_message = msg
                break
        
        if tool_message:
            # Parse the tool result from its content
            
            tool_result = json.loads(tool_message.content)["result"]
            print(f"Tool Result: {tool_result}")
            print(f"Expected Result: {expected_result}")
            
            if tool_result == expected_result:
                print(f"✅ Test Passed: {test['description']}")
                correct_tasks.append(test["description"])
            else:
                print(f"❌ Test Failed: {test['description']}")
        else:
            print("❌ No tool was called by the agent")

    print("\nCorrectly passed tests:", correct_tasks)

if __name__ == "__main__":
    main()