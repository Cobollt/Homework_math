import numpy as np

u = np.array([8, 2, 5])

movies = {
    "Film A — Action Movie": np.array([9, 1, 2]),
    "Film B — Comedy Movie": np.array([1, 9, 8]),
    "Film C — Drama Movie": np.array([7, 2, 6])
}

def cosine_similarity(u, v):
    dot_product = np.dot(u, v)
    norm_u = np.linalg.norm(u)
    norm_v = np.linalg.norm(v)
    return dot_product / (norm_u * norm_v)

scores = {}

for name, vector in movies.items():
    score = cosine_similarity(u, vector)
    scores[name] = score
    print(f"{name}: {score:.3f}")

best_movie = max(scores, key=scores.get)

print("\nНайкраща рекомендація:")
print(best_movie)