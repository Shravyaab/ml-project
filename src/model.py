import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

class MLModel:
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.is_trained = False
    
    def train(self, X, y):
        """Train the model."""
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        self.model.fit(X_train, y_train)
        self.is_trained = True
        return accuracy_score(y_test, self.model.predict(X_test))
    
    def predict(self, X):
        """Make predictions."""
        if not self.is_trained:
            raise ValueError("Model not trained")
        return self.model.predict(X)
    
    def save(self, path):
        """Save model."""
        joblib.dump(self.model, path)
    
    def load(self, path):
        """Load model."""
        self.model = joblib.load(path)
        self.is_trained = True