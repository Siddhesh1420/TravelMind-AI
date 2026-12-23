import os
import tempfile

_tmp = tempfile.mkdtemp()

os.environ["SECRET_KEY"] = "test-secret-not-real"
os.environ["MCP_SECRET_TOKEN"] = "test-mcp-token-not-real"
os.environ["GROQ_API_KEY"] = "test-groq-key-not-real"
os.environ["USERS_FILE"] = os.path.join(_tmp, "users.json")        # fill: file name for users
os.environ["TRIPS_FILE"] = os.path.join(_tmp, "trip_history.json")        # fill: file name for trips