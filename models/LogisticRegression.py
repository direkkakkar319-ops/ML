import numpy as np 

class LogisticRegression():
    """Logistic Regression from scratch"""

    def __init__(self, lr=0.01, n_iter=1000, threshold=0.5, tolerence=1e-4, lambda_=0.0):
        self.lr = lr 
        self.n_iter = n_iter
        self.threshold = threshold
        self.tolerence = tolerence 
        self.lambda_= lambda_
        self.b = None 
        self.w = None 
        self.loss_history = []

    def _sigmoid(self, z):
        """Returns the value between 0 and 1 as probability of a raw value"""
        return np.where(z>=0, 1 / (1 + np.exp(-z)), (np.exp(z) / (1 + np.exp(z))))


    def fit(self, X, y) -> None:
        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=float).ravel()
        
        r, c = X.shape

        self.w = np.zeros(c)
        self.b = 0.0
        self.loss_history = []

        for i in range(0, self.n_iter):
            z = X @ self.w + self.b
            y_pred = self._sigmoid(z)

            err = y_pred - y

            y_clip = np.clip(y_pred, 1e-15, 1 - 1e-15)

            # L(y, ŷ) = -[ y · log(ŷ) + (1 - y) · log(1 - ŷ) ] + (λ / 2m) · Σ wⱼ²
            loss = -np.mean(y * np.log(y_clip) + (1 - y) * np.log(1 - y_clip)) + (self.lambda_ / (2 * r)) * np.sum(np.square(self.w))            
            self.loss_history.append(loss) 
            
            if i>=2 and abs(self.loss_history[i-1]-self.loss_history[i]) < self.tolerence:
                break 

            w_gradient = (X.T @ err) / r + (self.lambda_ / r) * self.w
            b_gradient = np.mean(err)

            self.w = self.w - self.lr * w_gradient
            self.b = self.b - self.lr * b_gradient


    def predict_proba(self, X):
        """Gives the probability for the X"""
        if self.w is None:
            raise Exception("Train the model before using `.predict_proba()`")
        
        X = np.asarray(X, dtype=float)

        z = X @ self.w + self.b 

        return self._sigmoid(z)


    def predict(self, X):
        if self.w is None:
            raise Exception("Train the model before using `.predict()`")

        X = np.asarray(X, dtype=float)

        return (self.predict_proba(X)>=self.threshold).astype(int) 


if __name__ == "__main__":
    from sklearn.datasets import make_classification
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import mean_absolute_error
    X, y = make_classification(n_samples=500, n_features=5, random_state=42)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

    model = LogisticRegression() 
    model.fit(X_train, y_train)

    print(model.predict_proba(X_test))
    print(model.predict(X_test))
    print(mean_absolute_error(y_test, model.predict(X_test)))