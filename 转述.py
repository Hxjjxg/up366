import json

# Read the file content and remove the "var pageConfig"= prefix
with open('3.json', 'r', encoding='utf-8') as file:
    content = file.read()
    # Remove "var pageConfig"= prefix
    if content.startswith('"var pageConfig"='):
        content = content[len('"var pageConfig"='):]
    # Parse the cleaned content as JSON
    pageConfig = json.loads(content)

# Extract "question_type" from questionObj
question_type = pageConfig["questionObj"]["question_type"]

# Extract "analysis" from questions_list[0]
analysis = pageConfig["questionObj"]["analysis"]

# Print the extracted question_type
print(f"Question Type: {question_type}")

# Print the analysis (handling long string)
print("\nAnalysis:")
print(analysis)