import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib

def train_model():
    # Load the dataset
    data = pd.read_csv('sample_diabetes_data.csv')

    # Define features (X) and target (y)
    features = ['glucose_level', 'hba1c', 'age', 'bmi']
    target = 'has_diabetes'
    X = data[features]
    y = data[target]

    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Initialize and train the model
    model = LogisticRegression()
    model.fit(X_train, y_train)

    # Evaluate the model
    y_pred = model.predict(X_test)
    print(f"Model Accuracy: {accuracy_score(y_test, y_pred)}")

    # Save the trained model
    joblib.dump(model, 'diabetes_model.joblib')
    print("Model trained and saved as diabetes_model.joblib")

if __name__ == '__main__':
    train_model()
