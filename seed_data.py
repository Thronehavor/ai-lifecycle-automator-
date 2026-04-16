import time
import urllib.request
import urllib.error
import json

candidates = [
    {"id": "candidate_001_john_doe", "text": "Senior AI Architect with 10 years of Python, DevOps, and Machine Learning experience. Strong background in scalable microservices and Docker."},
    {"id": "candidate_002_jane_smith", "text": "Frontend Developer with React expertise. No AI experience."},
    {"id": "candidate_003_bob_jones", "text": "DevOps Engineer specializing in AWS, Terraform, and Kubernetes. Some experience with Python."},
    {"id": "candidate_004_alice_williams", "text": "Data Scientist with 5 years experience in NLP, PyTorch, and deep learning models. Familiar with FAISS and vector search."}
]

url = "http://localhost:8000/index-profile"
headers = {"Content-Type": "application/json"}

print("Waiting for Python engine to start... (checking for up to 30 seconds)")
engine_up = False
for i in range(15):
    try:
        # Check standard OpenAPI docs endpoint as a health check
        req = urllib.request.Request(url="http://localhost:8000/docs", method="GET")
        with urllib.request.urlopen(req) as response:
            if response.status == 200:
                engine_up = True
                print("Python Engine is up and responsive!")
                break
    except Exception as e:
        time.sleep(2)

if not engine_up:
    print("Engine might not be up yet, or is failing to start.")
    print("Please ensure your OPENROUTER_API_KEY inside the .env file is valid. A failing key throws an error when Uvicorn boots.")

print("\nSeeding candidates:")
for c in candidates:
    req = urllib.request.Request(url, data=json.dumps(c).encode(), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req) as response:
            res = json.loads(response.read())
            print(f"Added {c['id']} -> {res}")
    except urllib.error.HTTPError as e:
        error_info = e.read().decode('utf8')
        print(f"Failed to add {c['id']}. Exception: {e} | Details: {error_info}")
    except Exception as e:
        print(f"Failed to add {c['id']}: {e}")
