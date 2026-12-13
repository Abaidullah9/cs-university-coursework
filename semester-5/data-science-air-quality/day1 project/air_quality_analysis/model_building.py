from sklearn.neighbors import KNeighborsClassifier
from sklearn.cluster import KMeans
from sklearn.naive_bayes import GaussianNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.decomposition import PCA
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix, silhouette_score
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os
from utils import save_plot_with_path

def build_and_evaluate_models(preprocessing_info, output_folder):
    """Deliverable 3: Model Building & Prediction"""
    print("\n" + "=" * 60)
    print("3. MODEL BUILDING & PREDICTION")
    print("=" * 60)
    
    X_train = preprocessing_info['X_train']
    X_test = preprocessing_info['X_test']
    y_train = preprocessing_info['y_train']
    y_test = preprocessing_info['y_test']
    X_scaled = preprocessing_info['X_scaled']
    y = preprocessing_info['y']
    le_target = preprocessing_info['le_target']
    
    model_plots_folder = os.path.join(output_folder, 'Model_Plots')
    cm_folder = os.path.join(output_folder, 'Confusion_Matrices')
    results_folder = os.path.join(output_folder, 'Results')
    
    # Define 5 supervised models + 1 unsupervised model
    models = {
        "K-Nearest Neighbors": KNeighborsClassifier(n_neighbors=5),
        "Naive Bayes": GaussianNB(),
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10),
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42, C=1.0),
        "Support Vector Machine": SVC(kernel='rbf', random_state=42, probability=True)
    }
    
    accuracies = {}
    classification_reports = {}
    confusion_matrices = {}
    
    # Train and evaluate supervised models
    print("\nTraining 5 Supervised Machine Learning Algorithms...")
    for name, model in models.items():
        print(f"\n  Training {name}...")
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        
        acc = accuracy_score(y_test, y_pred)
        accuracies[name] = acc
        classification_reports[name] = classification_report(y_test, y_pred, 
                                                            target_names=le_target.classes_, 
                                                            output_dict=True)
        confusion_matrices[name] = confusion_matrix(y_test, y_pred)
        
        print(f"    Accuracy: {acc:.4f}")
    
    # Generate confusion matrices
    print("\nGenerating Confusion Matrices...")
    for name, cm in confusion_matrices.items():
        plt.figure(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                    xticklabels=le_target.classes_, 
                    yticklabels=le_target.classes_,
                    cbar_kws={'label': 'Count'})
        plt.title(f'Confusion Matrix: {name}\nAccuracy: {accuracies[name]:.4f}', fontsize=14)
        plt.xlabel('Predicted Label')
        plt.ylabel('True Label')
        plt.tight_layout()
        
        filename = name.lower().replace(' ', '_').replace('-', '_')
        save_plot_with_path(plt, cm_folder, f'confusion_matrix_{filename}.png')
        plt.show()
    
    # Train K-Means Clustering (Unsupervised)
    print("\nTraining K-Means Clustering (Unsupervised)...")
    kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
    kmeans_clusters = kmeans.fit_predict(X_scaled)
    silhouette_avg = silhouette_score(X_scaled, kmeans_clusters)
    print(f"  Silhouette Score: {silhouette_avg:.4f}")
    
    # Visualize K-Means Clustering
    print("\nVisualizing K-Means Clustering...")
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X_scaled)
    
    plt.figure(figsize=(10, 8))
    scatter = plt.scatter(X_pca[:, 0], X_pca[:, 1], c=kmeans_clusters, 
                          cmap='tab20c', s=30, alpha=0.6, edgecolors='k', linewidth=0.5)
    plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], 
               marker='*', s=300, c='red', label='Cluster Centers', edgecolors='k')
    plt.title(f'K-Means Clustering Visualization (2D PCA)\nSilhouette Score: {silhouette_avg:.4f}', fontsize=14)
    plt.xlabel(f'Principal Component 1 ({pca.explained_variance_ratio_[0]:.2%} variance)')
    plt.ylabel(f'Principal Component 2 ({pca.explained_variance_ratio_[1]:.2%} variance)')
    plt.colorbar(scatter, label='Cluster ID')
    plt.legend()
    plt.grid(True, alpha=0.3)
    save_plot_with_path(plt, model_plots_folder, 'kmeans_clustering.png')
    plt.show()
    
    # Model Accuracy Comparison
    print("\nGenerating Model Comparison Plot...")
    plt.figure(figsize=(12, 6))
    models_sorted = dict(sorted(accuracies.items(), key=lambda x: x[1], reverse=True))
    colors = plt.cm.Set3(np.linspace(0, 1, len(models_sorted)))
    bars = plt.bar(models_sorted.keys(), models_sorted.values(), color=colors, edgecolor='black')
    
    plt.title('Supervised Model Accuracies Comparison', fontsize=16)
    plt.xlabel('Model')
    plt.ylabel('Accuracy')
    plt.ylim(0, 1.1)
    plt.grid(True, alpha=0.3, axis='y')
    
    for bar, (name, acc) in zip(bars, models_sorted.items()):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 0.01,
                 f'{acc:.4f}', ha='center', va='bottom', fontweight='bold')
    
    plt.axhline(y=silhouette_avg, color='red', linestyle='--', linewidth=2, 
                label=f'K-Means Silhouette Score: {silhouette_avg:.4f}')
    plt.legend(loc='upper right')
    
    plt.tight_layout()
    save_plot_with_path(plt, model_plots_folder, 'model_accuracy_comparison.png')
    plt.show()
    
    # Save results to CSV
    results_df = pd.DataFrame({
        'Model': list(accuracies.keys()) + ['K-Means'],
        'Score': list(accuracies.values()) + [silhouette_avg],
        'Score_Type': ['Accuracy']*5 + ['Silhouette_Score']
    })
    
    results_path = os.path.join(results_folder, 'model_results_summary.csv')
    results_df.to_csv(results_path, index=False)
    print(f"\n✓ Model results saved to: {results_path}")
    
    # Save detailed classification reports
    for model_name, report in classification_reports.items():
        report_df = pd.DataFrame(report).transpose()
        report_path = os.path.join(results_folder, f'classification_report_{model_name.lower().replace(" ", "_")}.csv')
        report_df.to_csv(report_path)
    
    model_results = {
        'accuracies': accuracies,
        'classification_reports': classification_reports,
        'confusion_matrices': confusion_matrices,
        'kmeans': kmeans,
        'kmeans_clusters': kmeans_clusters,
        'silhouette_avg': silhouette_avg,
        'best_model': max(accuracies, key=accuracies.get),
        'best_accuracy': max(accuracies.values())
    }
    
    return model_results