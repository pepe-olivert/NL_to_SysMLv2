import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer
import sys
import os

parent_dir = os.path.abspath(os.path.join(os.getcwd(), ".."))
sys.path.append(parent_dir)

from utils.utils import *

def initialize_model(name = "all-MiniLM-L6-v2"):
    model = SentenceTransformer(name)
    return model

def extract_similar_descriptions(e, embeddings, k):
    similarities = cosine_similarity([e], embeddings)[0]
    top_indices = np.argsort(similarities)[-k:][::-1]
    return top_indices
    
def compute_embeddings_distance(sentence, model, k, path_to_dataset = DATASET_PATH):
    embedding = model.encode(sentence)
    df = load_dataset(path_to_dataset)
    """df1 = load_dataset("./data/training.csv")
    df2 = load_dataset("./data/validation.csv")

    df = pd.concat([df, df1, df2])"""

    def parse_embedding(embedding_str):
        embedding_str = embedding_str.strip("[]")
        return np.array(embedding_str.split(), dtype=np.float32)
    
    df["embeddings"] = df["embeddings"].apply(lambda x: parse_embedding(x))
    description_embeddings = np.vstack(df["embeddings"].values)
    nearest_descriptions = extract_similar_descriptions(embedding, description_embeddings, k)

    series = df.iloc[nearest_descriptions]["raw_content"]
    result = ",".join(series.astype(str))
    return result