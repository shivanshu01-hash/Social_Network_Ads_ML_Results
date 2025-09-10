# Social_Network_Ads Classifier Evaluation

This repository contains model evaluation results on the Social_Network_Ads dataset, comparing various classification algorithms with different scaling methods.

## Models Tested
- Logistic Regression
- Support Vector Machine (SVM)
- K-Nearest Neighbors (KNN)
- Decision Tree
- Naive Bayes (GaussianNB, MultinomialNB, BernoulliNB)

## Key Findings
- KNN and SVM with Standard Scaler achieved the highest accuracy (~95%)
- Feature scaling notably improved model performance for many classifiers
- Naive Bayes variants showed mixed results depending on scaling

## Visualizations
- Precision, Recall, and F1-Score for models with Standard Scaler
- Heatmap of accuracy by model and scaling type

![Precision/Recall/F1 Score](results/precision_recall_f1_standard_scaler.png)
![Accuracy Heatmap](results/accuracy_heatmap.png)


## Data Source
The dataset used is Social_Network_Ads (commonly available in ML datasets).

## License
MIT License

---

Feel free to contribute or raise issues!


## Usage

1. Clone the repo
2. Install dependencies:
