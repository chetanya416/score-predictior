import pandas as pd
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np
from sklearn import preprocessing
from sklearn.model_selection import train_test_split
import re
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
def predict_score(a, b, c, d):

    df = pd.read_csv("C:\\Users\\shini\\OneDrive\\Desktop\\ScorePredictor\\preprocessed_data.csv")
    X = df.iloc[:, 0:4]
    y = df.iloc[:, 4:6]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    rf_regressor = RandomForestRegressor(n_estimators=150, random_state=42)
    rf_regressor.fit(X_train, y_train)
    input_data = np.array([[a, b, c, d]])


    y_pred = rf_regressor.predict(input_data)

    # Make predictions on the test set
    #y_pred = rf_regressor.predict(X_test)
    return y_pred

    # Evaluate the model
    # mse = mean_squared_error(y_test, y_pred)
    # r2 = r2_score(y_test, y_pred)

    # Print evaluation metrics
    # print(f"Mean Squared Error (MSE): {mse}")
    # print(f"R² Score: {r2}")

    # Optional: Feature Importance
    # feature_importances = rf_regressor.feature_importances_
    # for i, col in enumerate(X.columns):
    #     print(f"Feature importance of {col}: {feature_importances[i]}")


#print(predict(104, 105.5, 106.2, 104))