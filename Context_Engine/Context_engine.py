import sys
import os

parent_dir = os.path.abspath(os.path.join(os.getcwd(), ".."))
sys.path.append(parent_dir)

from Context_Engine.functions import *
from utils.utils import *
from utils.config import *
from utils.openai_functions import *

class Context_Engine:
    def __init__(self, user_sentence):
        self.user_sentence = user_sentence
        self.model = initialize_model()

    def run(self, k = 3):
        return compute_embeddings_distance(self.user_sentence, self.model, k)
    


