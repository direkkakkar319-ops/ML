import numpy as np 


def _euclidean(X, y):
    total = 0

    for i in range(len(X)):
        total += np.square(X[i]-y[i])
    
    return  np.sqrt(total)


def _manhattan(X, y):
    total = 0 
    
    for i in range(len(X)):
        total += np.abs(X[i]-y[i])

    return total


def _minkowski(X, y, p):
    total = 0

    for i in range(len(X)):
        total += np.abs(X[i]-y[i]) ** p 
    
    return total ** (1 / p) 

_DISTANCES = {"euclidean": _euclidean , "manhattan": _manhattan, "minkowski": _minkowski}

def distances(metric:str, X, y, p):
    if metric not in _DISTANCES:
        raise ValueError(f"Wrong value is entered choose from this {list(_DISTANCES)}")
    
    if metric=="euclidean":
        return _euclidean(X, y)

    if metric == "manhattan":
        return _manhattan(X, y)

    if metric == "minkowski":
        return _minkowski(X, y, p)


class KNNBase():
    def __init__(self, n_neighbors:int, weights:str="distance", p:int=2, metric:str="euclidean"):
        self.n_neighbors = n_neighbors
        self.weights = weights 
        self.p = p 
        self.metric = metric 

        self.X_train = None 
        self.y_train = None 
        self.w = None 
        self.b = None 


    def fit(self, X, y):
        X = np.asarray(X, dtype=float) 
        y = np.asarray(y, dtype=float).ravel()


        if self.n_neighbors > len(X):
            raise ValueError("neighbours are more than the tranining samples")

        if len(X) != len(y):
            raise ValueError("X and y have different number of rows")

        self.X_train = X 
        self.y_train = y 

        return self 


    def _validate_data(self, X): 
        if self.X_train is None or self.y_train is None:
            raise("Train the mode before using `predict()`")
        
        X = np.asarray(X, dtype=float)
        
        if X.ndim == 1: 
            X = X.reshape(1, -1)

        if self.X_train != X:
            raise ValueError(f"Traning data has {len(self.X_train)} and the data give has {len(X)}")
        
        return X


    def _calculate_distances(self, X):
        X = self._validate_data(X)
        dists = []

        for x in X: 
            row = [distances(self.metric, x, x_train, self.p) for x_train in self.X_train]
            dists.append(row)

        return np.asarray(dists, dtype=float)


class KNNRegressor(KNNBase):
    def __init__(self, n_neighbors, weights = "distance", p = 2, metric = "euclidean"):
        super().__init__(n_neighbors, weights, p, metric)


    def predict(self, X):
        dists = self._calculate_distances(X)

        preds = []

        for row in dists:
            idx = np.argsort(row)[:self.n_neighbors]
            targets = self.y_train[idx]

            if self.weights == "uniform":
                pred = np.mean(targets)

            elif self.weights == "distance":
                d = dists[idx]
                zero = d == 0 

                if zero.any():
                    pred = np.mean(targets[zero])

                else:
                    w = 1/d 
                    pred =  np.sum(w * targets) / np.sum(w)
            
            preds.append(pred)

        return np.asarray(preds, dtype=float)


class KNNClassifier(KNNBase):
    def __init__(self, n_neighbors, weights = "distance", p = 2, metric = "euclidean"):
        super().__init__(n_neighbors, weights, p, metric)


    def predict(self, X):
        dists = self._calculate_distances(X)

        preds = []

        for row in dists:
            idx = np.argsort(row)[:self.n_neighbors]
            targets = self.y_train[idx]
            d = row[idx]

            # if self.weights == "uniform":
            #     votes = np.ones(len(targets))

            # elif self.weights == "distance":
            #     zero = d == 0

            #     if zero.any():
            #         targets = targets[zero]
            #         votes = np.ones(len(targets))
            #     else: 
            #         votes = 1/d 
                