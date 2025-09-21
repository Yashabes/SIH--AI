import os
from pinecone import Pinecone, ServerlessSpec
from dotenv import load_dotenv

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME = os.getenv("PINECONE_INDEX_NAME", "student-tasks")

pc = Pinecone(api_key=PINECONE_API_KEY)

# Use supported free tier region
if INDEX_NAME not in [i.name for i in pc.list_indexes()]:
    pc.create_index(
        name=INDEX_NAME,
        dimension=1536,  # Set this to your embedding size
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",
            region="us-east-1"
        )
    )

index = pc.Index(INDEX_NAME)

def query_pinecone(vector, top_k=3):
    response = index.query(vector=vector, top_k=top_k, include_metadata=True)
    return response

class Recommender:
    def __init__(self, pinecone_api_key, pinecone_env):
        self.pinecone_client = Pinecone(api_key=pinecone_api_key, environment=pinecone_env)

    def query_tasks(self, student_profile):
        # Construct the query based on the student's profile
        query_vector = self.generate_embedding(student_profile)
        results = self.pinecone_client.query(index="task-bank", vector=query_vector, top_k=5)
        return self.format_results(results)

    def generate_embedding(self, student_profile):
        # Generate an embedding for the student's profile
        # This function should implement the logic to create an embedding
        pass

    def format_results(self, results):
        # Format the results from Pinecone into a structured format
        structured_results = []
        for match in results['matches']:
            structured_results.append({
                'task_id': match['id'],
                'task_metadata': match['metadata'],
                'score': match['score']
            })
        return structured_results