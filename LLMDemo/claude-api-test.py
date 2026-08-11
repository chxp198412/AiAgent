from dotenv import load_dotenv
import anthropic

# Load environment variables from .env (e.g. ANTHROPIC_API_KEY)
load_dotenv()

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from environment

# Send a single message request to Claude
response = client.messages.create(
    model="claude-sonnet-4-6",      # which Claude model to use
    max_tokens=1024,               # max tokens allowed in the reply
    messages=[{"role": "user", "content": "Say hello in one sentence."}]  # conversation history
)

# response.content is a list of content blocks (text, thinking, tool_use, ...)
# only print the text blocks
for block in response.content:
    if block.type == "text":
        print(block.text)
