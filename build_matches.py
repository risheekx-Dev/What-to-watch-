"""Keep only the top 5 matches per movie, so the app doesn't need similarity.pkl."""
import pickle

import numpy as np

similarity = pickle.load(open('similarity.pkl', 'rb'))

# Position 0 is the movie itself, so keep positions 1 to 5
top_matches = np.argsort(-similarity, axis=1, kind='stable')[:, 1:6].astype('int16')

np.save('top_matches.npy', top_matches)
print("Saved top_matches.npy", top_matches.shape)
