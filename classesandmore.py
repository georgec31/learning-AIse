from itertools import permutations
from itertools import combinations
from fractions import Fraction
import math
import operator
from collections import Counter
import random
import sys
sys.set_int_max_str_digits(0)
import numpy as np
class vector(object):
    def __init__(self,elements):
        self.elements = elements
        if not isinstance(elements, list):
            raise TypeError("vector must be a list")
        converted = []
        for element in elements:
            if isinstance(element,int):
                converted.append(float(element))
            elif isinstance(element,float):
                converted.append(element)
            else:
                raise TypeError("vector elements must be floats")
        self.elements = converted
        self.length = len(elements)
    def __add__(self,other):
        if self.length != other.length:
            raise ValueError("vectors must be the same length")
        return vector([x + y for x, y in zip(self.elements,other.elements)])
    def scalar(self,value):
        return vector([value * x for x in self.elements])
    def softmax(self,temperature):
        exp_vals = vector([math.exp(value/temperature) for value in self.elements])
        denom = sum(exp_vals.elements)
        return exp_vals.scalar(1 / denom)
    def __repr__(self):
        return f"vector({self.elements})"
class matrix(object):
    def __init__(self, vectors):
        if not isinstance(vectors,list):
            raise TypeError("matrix must be a list (of lists)")
        self.rows = vectors
        self.height = len(vectors)
        if self.height == 0:
            raise ValueError("your matrix has no rows")
        self.width = vectors[0].length
        for vec in vectors:
            if not isinstance(vec,vector):
                raise ValueError("matrix must be formed of vectors")
            if vec.length != self.width:
                raise ValueError("rows must be the same length")
    def __add__(self,other):
        if self.height != other.height:
            raise ValueError("matrices must be the same height")
        elif self.width != other.width:
            raise ValueError("matrices must be the same width")
        return matrix([x + y for x,y in zip(self.rows,other.rows)])
    def scalar(self,value):
        return matrix([vec.scalar(value) for vec in self.rows])
    def __matmul__(self, other):
        if self.width != other.height:
            raise ValueError("check your dimensions buddy")
        creating = []
        for i in range(self.height):
            vec = self.rows[i]
            new = []
            for j in range(self.width):
                # here we need to compute the dot product
                tot = 0
                for k in range(self.width):
                    first = vec.elements[k]
                    second = other.rows[k]
                    second = second.elements[j]
                    tot += first * second
                new.append(tot)
            creating.append(vector(new))
        return matrix(creating)
    def __repr__(self):
        return f"matrix({self.rows})"
def softmax(arr,temperature):
    if type(arr) != np.ndarray:
        raise TypeError("argument should be an array")
    if arr.ndim != 1:
        raise TypeError("let's just do a vector for now")
    newish = np.array([math.exp(val/temperature) for val in arr])
    denom = sum(newish)
    return newish * (1 / denom)

temperature = 1
n_vocab = 128
d_embed = 100
embedding_matrix = np.random.randn(d_embed,n_vocab) * 0.02
    # this starts off random, but then gets trained


# I need to take string in, convert to list of tokens, get positions of tokens in embedding matrix, hence convert string to matrix
# then we do an inference pass to get the predicted next token
# yeah, I can have a physical copy of the vocabulary in here as all of the individual symbols (bytes?) and then remaining 500-x reserved for common English words
    # no, at this point I'll do just ASCII, which is embedded here in this version of Python, right?
    # ord and chr

# sorry, let me think...what should the characters be? Do I have to include unicode emojis? Fuck that.
# uhh, or is there a better size to go with?

def string_to_tokens(string):
    # return a list
        # actually...this can just be the individual characters
        # so, a list of characters
    return list(string)
def token_to_index(string):
    # this would be different if we moved from just individual characters to tokens
    # there's also the trouble of now, how big do we have to make the dictionary?
    return ord(string)
def string_to_matrix(string):
    list_of_tokens = string_to_tokens(string)
    list_of_token_indices = [token_to_index(token) for token in list_of_tokens]
    M = matrix(embedding_matrix[i] for i in list_of_token_indices)
    return M
# not sure that these functions are correct

string_S='abc'
activation_matrix = string_to_matrix(string_S)
# this will be what passes through, so starts off by taking vectors from embedding_matrix
unembedding_matrix = np.random.randn(n_vocab,d_embed) * 0.02
pre_dist = unembedding_matrix @ activation_matrix
    # apply softmax to turn into distribution, from which to sample
next_token_dist = softmax(pre_dist,temperature)
n_samples = 100
samples = np.random.choice(next_token_dist, n_samples, p=next_token_dist)
    # I know _a_ way to get the probability, but that's not what I want to do
    # the way would be to get a random float in [0,1], and compare to the ongoing sum in next_token_dist
    # I'm sure there's a better way than mine, and the one I took from StackOverflow, in the standard ones
# assume that provides the index