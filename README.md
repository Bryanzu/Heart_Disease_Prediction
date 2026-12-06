# Heart Disease Prediction

This project explores a machine learning workflow for predicting whether a patient is likely to have heart disease based on clinical and demographic features. The work is implemented in a Jupyter notebook and includes data cleaning, exploratory analysis, preprocessing, model comparison, and hyperparameter tuning.

## Project Overview

The notebook uses a heart disease dataset to build and evaluate classification models. The main goal is to identify the best-performing model for predicting the target column, HeartDisease.

## What’s Included

- Exploratory Data Analysis (EDA)
- Handling outliers using z-score methodology
- Data preprocessing with one-hot encoding and scaling
- Training and evaluation of multiple classifiers
- Hyperparameter tuning using RandomizedSearchCV and GridSearchCV
- Cross-validation for reliable model comparison

## Models Explored

The notebook compares several classification algorithms, including:

- Support Vector Machine (SVM)
- Random Forest Classifier
- Gaussian Naive Bayes
- K-Nearest Neighbors (KNN)
- Logistic Regression

## Dataset

The project uses the file heart.csv, which contains features such as:

- Age
- Sex
- ChestPainType
- RestingBP
- Cholesterol
- FastingBS
- RestingECG
- MaxHR
- ExerciseAngina
- Oldpeak
- ST_Slope
- HeartDisease (target variable)

## Project Structure

- heart_disease_pred.ipynb - main notebook containing the full analysis and modeling workflow
- heart.csv - dataset used for training and evaluation
- README.md - project description and usage guide

## Technologies Used

- Python
- pandas
- numpy
- matplotlib
- seaborn
- scipy
- scikit-learn

## Installation

Make sure you have Python installed, then install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn scipy scikit-learn jupyterlab
```

## How to Run

1. Clone or download this repository.
2. Open the notebook in Jupyter Notebook or VS Code.
3. Run the cells from top to bottom.
4. Review the model comparison and tuning results.

## Workflow Summary

1. Load the dataset.
2. Explore the data and check for missing values/outliers.
3. Split the data into training and testing sets.
4. Build preprocessing pipelines for categorical and numeric features.
5. Train multiple models and compare their performance.
6. Tune the best-performing models using cross-validation.

## Future Improvements

Possible next steps for this project include:

- Comparing additional models such as XGBoost or CatBoost
- Adding feature importance visualizations
- Creating a web app or API for predictions
- Using explainability tools like SHAP to interpret results

## Docker Setup

This project was containerized for deployment using Docker. The Docker image sets up a Python environment, installs the required dependencies, and runs the FastAPI application on port 8000.

### Build the Docker image

```bash
docker build -t heart-disease-api .
```

### Run the Docker container

```bash
docker run -d -p 8000:8000 --name heart-disease-api heart-disease-api
```

The API can then be accessed at:

- http://localhost:8000
- http://localhost:8000/docs

## AWS EC2 Deployment

The trained model and API were also deployed to an AWS EC2 instance so the service can be accessed remotely in the browser.

### Live deployment

- API Docs: http://54.227.162.102:8000/docs
- Application URL: http://54.227.162.102:8000

### Deployment summary

- Created a Docker image for the FastAPI app
- Exposed the app on port 8000
- Launched the container on an AWS EC2 instance
- Verified the API documentation endpoint was running successfully

## License

This project is intended for educational and personal use.
.................................................................................................................