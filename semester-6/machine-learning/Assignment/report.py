import os
from fpdf import FPDF

# --- CONFIGURATION ---
PDF_FILENAME = "CS351_Final_Project_Report.pdf"

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 14)
        self.cell(0, 8, 'Handwritten Urdu Alphabets Recognition System', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'{self.page_no()}/8', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 14)
        self.set_fill_color(220, 230, 240)
        self.cell(0, 10, title, 0, 1, 'L', 1)
        self.ln(4)

    def chapter_body(self, text):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 6, text)
        self.ln(4)

    def add_image(self, image_path, width=150, center=True):
        if os.path.exists(image_path):
            x = (210 - width) / 2 if center else 10
            self.image(image_path, x=x, w=width)
            self.ln(5)
        else:
            self.set_font('Arial', 'I', 10)
            self.set_text_color(255, 0, 0)
            self.cell(0, 10, f'[Image not found: {image_path}]', 0, 1, 'C')
            self.set_text_color(0, 0, 0)
            self.ln(5)

# --- CREATE PDF ---
pdf = PDF()
pdf.add_page()

# --- PAGE 1: Introduction, Problem Statement, Dataset & Methodology ---
pdf.chapter_title('Introduction')
intro_text = (
    "Handwritten Urdu alphabet recognition is a practical computer vision task with immediate real-world use in "
    "education, digitization, and accessibility. Compared to clean scanned datasets, mobile-captured handwriting "
    "introduces substantial variability in lighting, noise, focus, and writing style. This report presents a complete "
    "end-to-end machine learning solution that starts from data collection and preprocessing and ends with trained "
    "models, evaluation, and deployment-ready inference scripts."
)
pdf.chapter_body(intro_text)

pdf.chapter_title('Problem Statement')
problem_text = (
    "The objective is to design and implement a system that recognizes handwritten Urdu alphabets captured in "
    "real-world conditions using mobile phone cameras, remaining robust to noise and lighting changes."
)
pdf.chapter_body(problem_text)

pdf.chapter_title('Dataset Collection')
dataset_text = (
    "Images were captured by the student and organized into per-class folders. To reduce bias, multiple samples "
    "per class were captured with slight variations in stroke thickness, size, and writing angle. The dataset "
    "contains all Urdu alphabet classes."
)
pdf.chapter_body(dataset_text)

pdf.chapter_title('Methodology')
methodology_text = (
    "The system follows a complete ML workflow:\n"
    "1. Data acquisition: capture and organize images by class.\n"
    "2. Preprocessing: resize to 64x64, convert to grayscale, and normalize.\n"
    "3. Dataset split: 80% Training and 20% Validation partitions.\n"
    "4. Model training: A Custom CNN baseline and a Random Forest classical ML model for comparison.\n"
    "5. Evaluation: Compute Accuracy, F1-Macro, and generate Confusion Matrices."
)
pdf.chapter_body(methodology_text)

# --- PAGE 2: Preprocessing, Architecture, Results & Analysis ---
pdf.add_page()
pdf.chapter_title('Preprocessing')
prep_text = (
    "Preprocessing is essential because raw mobile images contain noise. The images were resized to 64x64 to "
    "standardize dimensions, converted to grayscale to reduce complexity, and normalized to stabilize gradients."
)
pdf.chapter_body(prep_text)

pdf.chapter_title('Model Architecture')
arch_text = (
    "CNN (Primary Deep Learning Model):\n"
    "The CNN consists of multiple convolution and max-pooling blocks to capture low-level edges and high-level "
    "stroke patterns, followed by a fully connected classifier. It trained rapidly, reaching near-perfect training "
    "accuracy by epoch 9.\n\n"
    "Random Forest (Classical ML Model):\n"
    "As an alternative approach to leverage ensemble learning on limited data, a Random Forest of 100 decision "
    "trees was trained using flattened 1D arrays (4096 features) of the 64x64 images."
)
pdf.chapter_body(arch_text)

pdf.chapter_title('Results')
results_text = (
    "The final metrics revealed an incredibly tight race: both the Random Forest and the CNN achieved approximately "
    "88% validation accuracy. However, the Random Forest edged out a victory in the F1-Macro score (0.88 vs 0.87), "
    "proving it was slightly more balanced across all 39 distinct letter classes."
)
pdf.chapter_body(results_text)

pdf.chapter_title('Comparative Analysis')
analysis_text = (
    "A critical comparison was performed to evaluate model selection trade-offs. While the CNN offers deep spatial "
    "feature extraction, it is inherently 'data-hungry' and began to overfit (memorizing the training data perfectly "
    "but plateauing on validation data). The Random Forest, however, is an ensemble of 100 decision trees, which "
    "naturally resists overfitting. Because the characters were centered during preprocessing, the Random Forest "
    "successfully mapped specific flattened pixel activations to character classes, allowing classical ML to slightly "
    "outperform deep learning on this specific scale of data."
)
pdf.chapter_body(analysis_text)

# --- PAGE 3: CNN Curves ---
pdf.add_page()
pdf.chapter_title('Training Curves (CNN)')
pdf.chapter_body(
    "The plots below display the Accuracy and Loss convergence of the CNN over 15 Epochs. Notice the clear sign "
    "of overfitting: the training accuracy (blue) reaches nearly 1.0 (100%), while the validation accuracy (orange) "
    "plateaus around 0.88. This indicates the model lacks enough varied data to generalize perfectly."
)
pdf.add_image('cnn_training_curves.png', width=140)

# --- PAGE 4: CNN Matrix ---
pdf.add_page()
pdf.chapter_title('Confusion Matrix (CNN)')
pdf.chapter_body(
    "The detailed prediction heat map for the CNN on the validation set shows a strong true-positive diagonal. "
    "Misclassifications are scattered but primarily occur between structurally similar characters (e.g., characters "
    "sharing the same base shape but differing only by the number of dots)."
)
pdf.add_image('cnn_confusion_matrix.png', width=165)

# --- PAGE 5: RF Curves ---
pdf.add_page()
pdf.chapter_title('Training Curves (Random Forest)')
pdf.chapter_body(
    "The plot below tracks the validation accuracy of the Random Forest as the ensemble grows from 5 to 100 decision trees. "
    "It demonstrates the power of ensemble learning: as more weak learners (trees) are added, the overall prediction "
    "accuracy climbs smoothly and stabilizes near 88% without succumbing to deep-learning-style overfitting."
)
pdf.add_image('rf_training_curve.png', width=150)

# --- PAGE 6: RF Matrix ---
pdf.add_page()
pdf.chapter_title('Confusion Matrix (Random Forest)')
pdf.chapter_body(
    "The Random Forest confusion matrix exhibits an incredibly dense true-positive diagonal. Certain classes like "
    "'Alif_mada', 'Swad', and 'Ttay' achieved perfect or near-perfect recall (counts of 14 to 15), proving that the "
    "flattened pixel arrays contained enough spatial variance for the decision trees to split effectively."
)
pdf.add_image('rf_confusion_matrix.png', width=165)

# --- PAGE 7: Comparison, Conclusion & Future Improvements ---
pdf.add_page()
pdf.chapter_title('Model Comparison')
pdf.chapter_body(
    "The side-by-side performance evaluation confirms that while Accuracy was effectively tied at 0.88, the Random "
    "Forest achieved a slightly higher F1-Macro score (0.88 vs 0.87). This indicates the classical ensemble handled "
    "difficult, under-represented letters marginally better than the CNN."
)
pdf.add_image('model_comparison.png', width=130)

pdf.chapter_title('Conclusion')
conclusion_text = (
    "This project demonstrates a complete end-to-end machine learning pipeline for handwritten Urdu alphabet "
    "recognition. Through structured preprocessing, robust modeling (CNN and Random Forest), and systematic "
    "evaluation, the system successfully categorizes alphabets from real-world mobile images with ~88% accuracy. "
    "The comparative analysis highlights that for smaller datasets, classical ensemble methods like Random Forest "
    "can match or slightly outperform deeper CNN architectures."
)
pdf.chapter_body(conclusion_text)

pdf.chapter_title('Future Improvements')
future_text = (
    "- Expand the dataset with more writers and capture conditions.\n"
    "- Add elastic deformation augmentation to simulate handwriting variability.\n"
    "- Incorporate automatic background removal for improved robustness.\n"
    "- Build a lightweight mobile application for real-time capture and prediction."
)
pdf.chapter_body(future_text)

# Save
pdf.output(PDF_FILENAME)
print(f"Success! Final Report generated as: {PDF_FILENAME}")