import json

# Read the file content and remove the "var pageConfig" prefix
with open('1.json', 'r', encoding='utf-8') as file:
    content = file.read()
    # Remove "var pageConfig"=
    if content.startswith('"var pageConfig"='):
        content = content[len('"var pageConfig"='):]
    # Parse the cleaned content as JSON
    pageConfig = json.loads(content)

# Extract "question_type" from questionObj
question_type = pageConfig["questionObj"]["question_type"]

# Extract "content" from answers_list
contents = [answer["content"] for answer in pageConfig["questionObj"]["questions_list"][0]["answers_list"]]

# Print the extracted question_type
print(f"Question Type: {question_type}")

# Print the extracted content
for i, content in enumerate(contents, 1):
    print(f"Content {i}: {content}")