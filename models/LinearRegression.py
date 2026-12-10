import numpy as np

class LinearRegression():
    """LinearRegression model from scratch"""

    def __init__(self, lr=0.01, iter=1000, l2=0.0):
        self.lr = lr 
        self.iter = iter
        self.l2 = l2 
        self.w = None
        self.b = None
    

    def fit(self, X, y) -> None:
        """Fitting the data in the model"""
        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=float).ravel()
        r, c = X.shape

        self.w = np.zeros(c)
        self.b = 0.0
        self.loss_history = []

        for _ in range(self.iter):
            # Step1: predict the value for y
            y_pred = X @ self.w + self.b

            # Step2: Note the error and find the loss
            err = y_pred - y 
            loss = np.mean(err**2) + self.l2 * np.sum(np.square(self.w)) #mean squared error we used
            self.loss_history.append(loss)
            
            # step3: calculating the gradients
            w_gradient = (X.T @ err) * (2 / r) + 2 * self.l2 * self.w
            b_gradient = np.sum(err) * (2 / r)
            
            # step 4: updating the weight and biase
            self.w = self.w - self.lr * w_gradient
            self.b = self.b - self.lr * b_gradient


    def predict(self, X):
        """predicting the output for X"""
        if self.w is None:
            raise Exception("Model is not trained yet")   

        X = np.asarray(X, dtype=float)

        return X @ self.w + self.b

# Testing the working of the model
if __name__ == "__main__":
    from sklearn.datasets import fetch_california_housing   
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler
    from sklearn.metrics import r2_score

    data = fetch_california_housing()
    X, y = data.data, data.target
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=50)

    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    model = LinearRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    print(f"R2 score {r2_score(y_test, y_pred)}")
