import matplotlib.pyplot as plt
import pandas as pd

models = ["Logistic Regression", "SVM", "KNN", "Decision Tree", "GaussianNB", "MultinomialNB", "BernoulliNB"]
accuracy_without_scaling = [0.91, 0.82, 0.84, 0.91, 0.93, 0.56, 0.72]
accuracy_standard_scaler = [0.92, 0.95, 0.95, 0.91,0.91, 0.00, 0.82]
accuracy_normalizer = [0.725, 0.725, 0.6625, 0.5750, 0.2750, 0.7250, 0.7250]

df = pd.DataFrame({
    "Model": models,
    "Without Scaling": accuracy_without_scaling,
    "Standard Scaler": accuracy_standard_scaler,
    "Normalizer": accuracy_normalizer
})

plt.figure(figsize=(10, 6))
plt.plot(df['Model'], df['Without Scaling'], marker='o', label='Without Scaling')
plt.plot(df['Model'], df['Standard Scaler'], marker='o', label='Standard Scaler')
plt.plot(df['Model'], df['Normalizer'], marker='o', label='Normalizer')

plt.xlabel("Model")
plt.ylabel("Accuracy")
plt.title("Model Accuracy Comparison")
plt.ylim(0, 1)
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()
